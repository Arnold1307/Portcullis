"""Inventar der Geheimnisse und Rollenkatalog. Beides sind Dateien, geändert wird per Pull Request."""

import re
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

import yaml

ROLE = re.compile(r"[a-z]+(?:\.[a-z]+)+")
FORBIDDEN = {"value", "wert", "password", "secret"}
APPROVAL = {"po", "portfolio", "security", "architektur", "release_manager"}


@dataclass(frozen=True)
class Secret:
    name: str
    owner: str
    storage: str
    rotation_days: int
    last_rotated: date | None
    repos: tuple[str, ...]

    def due(self) -> date | None:
        return self.last_rotated + timedelta(days=self.rotation_days) if self.last_rotated else None


def read(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"{path}: erwartet wird eine Zuordnung")
    return data


def secrets(path: Path) -> list[Secret]:
    found = []
    for name, item in (read(path).get("secrets") or {}).items():
        if FORBIDDEN & set(item):
            raise ValueError(f"{path}: {name} enthält einen Wert. Ins Inventar gehören nur Angaben über Geheimnisse.")
        rotated = item.get("last_rotated")
        found.append(Secret(name, item.get("owner") or "", item.get("storage") or "",
                            int(item.get("rotation_days", 90)), rotated if isinstance(rotated, date) else None,
                            tuple(item.get("repos") or ())))
    return found


def secret_problems(items: list[Secret], today: date, warn_days: int = 14) -> list[tuple[str, str]]:
    found = []
    for item in items:
        if not item.owner or not item.storage:
            found.append(("error", f"{item.name}: owner oder storage fehlt"))
        due = item.due()
        if due is None:
            found.append(("error", f"{item.name}: noch nie rotiert oder Datum unbekannt"))
        elif due < today:
            found.append(("error", f"{item.name}: Rotation überfällig seit {due} ({item.owner})"))
        elif due <= today + timedelta(days=warn_days):
            found.append(("warning", f"{item.name}: Rotation fällig am {due} ({item.owner})"))
    return found


def role_problems(data: dict) -> list[str]:
    """Rollen brauchen Empfänger und Absender, Agenten bekommen nie eine Freigaberolle."""
    found, apps = [], data.get("apps") or {}
    roles = data.get("app_roles") or {}
    for name, item in roles.items():
        if not ROLE.fullmatch(name):
            found.append(f"App-Rolle {name}: Form ist bereich.recht")
        if not item.get("receiver"):
            found.append(f"App-Rolle {name}: receiver fehlt, niemand prüft sie")
    used = set()
    for app, item in apps.items():
        for role in item.get("app_roles") or []:
            used.add(role)
            if role not in roles:
                found.append(f"{app} nutzt die unbekannte App-Rolle {role}")
        human = set(item.get("responsibilities") or []) & APPROVAL
        if item.get("kind") == "agent" and human:
            found.append(f"{app} ist ein Agent und darf nicht {', '.join(sorted(human))} sein")
    found += [f"App-Rolle {name} nutzt niemand" for name in roles if name not in used]
    groups: dict[str, str] = {}
    for name, item in (data.get("responsibilities") or {}).items():
        group = item.get("group")
        if not group:
            found.append(f"Verantwortung {name}: group fehlt")
        elif group in groups:
            found.append(f"Gruppe {group} steht für {groups[group]} und {name}")
        groups[group] = name
    return found


def review(data: dict, members: dict[str, list[str]], today: date) -> str:
    """Liste zum Bestätigen: Wer hat welche Verantwortung, welcher Dienst welche Rolle?"""
    lines = [f"# Rezertifizierung {today}", "", "Bestätigte Zeilen ankreuzen. Offene Zeilen werden nach dem "
             f"{today + timedelta(days=14)} entzogen.", "", "## Menschen", ""]
    for name, item in (data.get("responsibilities") or {}).items():
        people = members.get(item.get("group"), [])
        lines += [f"### {name} ({item.get('group')})", "", *[f"- [ ] {person}" for person in sorted(people)]]
        lines += ["- Niemand, die Aufgabe ist unbesetzt", ""] if not people else [""]
    lines += ["## Dienste und Agenten", ""]
    for app, item in (data.get("apps") or {}).items():
        lines += [f"- [ ] {app}: {', '.join(item.get('app_roles') or []) or 'keine Rolle'}"]
    return "\n".join([*lines, ""])
