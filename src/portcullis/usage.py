"""Findet Geheimnisse, die ein Repo braucht. Liest Namen und Fundorte, gibt nie Werte aus."""

import re
from dataclasses import dataclass
from pathlib import Path

SKIP = {".git", "node_modules", "target", "dist", "build", "out", ".venv", "__pycache__", "test", "tests", "e2e"}
SECRET = re.compile(r"(?:^|_)(?:PASSWORD|PASSWD|SECRET|TOKEN|API_?KEY|PRIVATE_KEY|ENCRYPTION_KEY|SIGNING_KEY|"
                    r"SSH_KEY|CREDENTIALS)$")
BUILT_IN = {"GITHUB_TOKEN", "ACTIONS_RUNTIME_TOKEN"}
WORKFLOW = re.compile(r"\bsecrets\.([A-Za-z_][A-Za-z0-9_]*)")
# ${NAME}, ${NAME:-vorgabe} (Compose), ${NAME:?fehler} (Pflicht), ${NAME:vorgabe} (Spring)
VARIABLE = re.compile(r"\$\{([A-Z][A-Z0-9_]*)(?::([-?+=]?)([^}]*))?\}")
EXAMPLE = re.compile(r"^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)\s*=", re.MULTILINE)
ALLOW = re.compile(r"#\s*portcullis:allow\s+\S")  # Begründung ist Pflicht
HARMLESS = re.compile(r"^\s*$|^\$|^(?:null|none|unset)$", re.IGNORECASE)


@dataclass(frozen=True)
class Use:
    name: str
    path: str
    line: int
    default: bool = False  # im Code steht ein Ersatzwert


def _kind(path: Path) -> str | None:
    name = path.name.lower()
    if path.suffix in (".yml", ".yaml") and ".github" in path.parts:
        return "workflow"
    if re.search(r"compose.*\.ya?ml$", name) or re.match(r"application.*\.(ya?ml|properties)$", name):
        return "config"
    return "example" if re.match(r"(\.?env[.-].*example|\.env\.example|.*\.env\.example)$", name) else None


def _scan(text: str, kind: str):
    for number, line in enumerate(text.splitlines(), 1):
        code = line.split(" #", 1)[0] if kind != "example" else line
        if code.lstrip().startswith("#"):
            continue
        if kind == "workflow":
            yield from ((name, number, False) for name in WORKFLOW.findall(code))
        elif kind == "example":
            yield from ((name, number, False) for name in EXAMPLE.findall(code) if SECRET.search(name))
        else:
            for name, operator, value in VARIABLE.findall(code):
                if SECRET.search(name):
                    risky = operator not in ("?", "+") and not HARMLESS.match(value) and not ALLOW.search(line)
                    yield name, number, risky


def scan(root: Path) -> list[Use]:
    found = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if SKIP.intersection(relative.parts) or not path.is_file() or not (kind := _kind(relative)):
            continue
        for name, line, default in _scan(path.read_text(encoding="utf-8-sig", errors="replace"), kind):
            if name not in BUILT_IN:
                found.append(Use(name, relative.as_posix(), line, default))
    return found
