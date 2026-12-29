"""Geheimnisse und Rollen im Blick. Exit-Codes: 0 in Ordnung, 1 Befund, 2 Fehler."""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from portcullis import catalog, usage

SECRETS, ROLES = Path("catalog/secrets.yaml"), Path("catalog/roles.yaml")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="portcullis", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    scan = commands.add_parser("scan", help="benötigte Geheimnisse und Standardpasswörter finden")
    scan.add_argument("repos", nargs="+", type=Path)
    scan.add_argument("--inventory", type=Path, help="gegen dieses Inventar abgleichen")

    init = commands.add_parser("init", help="Inventar aus den Funden vorbereiten")
    init.add_argument("repos", nargs="+", type=Path)
    init.add_argument("--out", type=Path, default=SECRETS)

    check = commands.add_parser("check", help="Rotation und Rollenkatalog prüfen")
    check.add_argument("--inventory", type=Path, default=SECRETS)
    check.add_argument("--roles", type=Path, default=ROLES)

    owner = commands.add_parser("owner", help="Wem gehört ein Geheimnis?")
    owner.add_argument("name")
    owner.add_argument("--inventory", type=Path, default=SECRETS)

    review = commands.add_parser("review", help="Liste zur Rezertifizierung erzeugen")
    review.add_argument("--roles", type=Path, default=ROLES)
    review.add_argument("--members", required=True, type=Path, help="JSON: Gruppe -> Liste der Mitglieder")
    review.add_argument("--out", type=Path, default=Path("out/review.md"))
    return parser


def _scan(args) -> int:
    known = {item.name: item for item in catalog.secrets(args.inventory)} if args.inventory else None
    errors, seen = 0, set()
    for repo in args.repos:
        uses, name = usage.scan(repo), repo.resolve().name
        seen |= {use.name for use in uses}
        for use in uses:
            if use.default:
                errors += 1
                print(f"ERROR   DEFAULT_SECRET   {name}/{use.path}:{use.line}: {use.name} hat einen Standardwert")
        if known is not None:
            for secret in sorted({use.name for use in uses} - set(known)):
                errors += 1
                place = next(use for use in uses if use.name == secret)
                print(f"ERROR   NOT_IN_INVENTORY {name}/{place.path}:{place.line}: {secret}")
        print(f"{name}: {len({use.name for use in uses})} Geheimnisse")
    for unused in sorted(set(known or {}) - seen):
        print(f"WARNING UNUSED           {unused} steht im Inventar, wird aber nirgends gebraucht")
    return 1 if errors else 0


def _init(args) -> int:
    if args.out.exists():
        raise ValueError(f"{args.out} gibt es schon")
    names: dict[str, set[str]] = {}
    for repo in args.repos:
        for use in usage.scan(repo):
            names.setdefault(use.name, set()).add(repo.resolve().name)
    lines = ["# Nur Angaben über Geheimnisse, nie Werte.", "secrets:"]
    for name in sorted(names):
        lines += [f"  {name}:", '    owner: ""', '    storage: ""', "    rotation_days: 90", "    last_rotated: null",
                  f"    repos: [{', '.join(sorted(names[name]))}]"]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"{args.out}: {len(names)} Geheimnisse, Besitzer und Ablage bitte ergänzen")
    return 0


def _check(args) -> int:
    found = catalog.secret_problems(catalog.secrets(args.inventory), date.today()) if args.inventory.is_file() else []
    if args.roles.is_file():
        found += [("error", text) for text in catalog.role_problems(catalog.read(args.roles))]
    if not args.inventory.is_file() and not args.roles.is_file():
        raise ValueError(f"Weder {args.inventory} noch {args.roles} gibt es")
    for level, text in found:
        print(f"{level.upper():8}{text}")
    errors = sum(level == "error" for level, _ in found)
    print(f"{errors} Fehler, {len(found) - errors} Hinweise")
    return 1 if errors else 0


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.command == "scan":
            return _scan(args)
        if args.command == "init":
            return _init(args)
        if args.command == "check":
            return _check(args)
        if args.command == "owner":
            item = next((s for s in catalog.secrets(args.inventory) if s.name == args.name), None)
            print(item.owner if item and item.owner else "security (kein Besitzer eingetragen)")
            return 0 if item and item.owner else 1
        members = json.loads(args.members.read_text(encoding="utf-8"))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(catalog.review(catalog.read(args.roles), members, date.today()), encoding="utf-8")
        print(args.out)
        return 0
    except (OSError, ValueError, AttributeError) as error:
        print(f"Fehler: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
