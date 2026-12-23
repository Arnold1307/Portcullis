"""Vorführung: Standardpasswort finden, Inventar anlegen, überfällige Rotation melden."""

import json
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from portcullis.cli import main  # noqa: E402

DEMO = ROOT / "out/demo"
REPO, INVENTORY = DEMO / "shop", DEMO / "catalog/secrets.yaml"


def run(expected: int, *args) -> None:
    print("\n$ portcullis", *args, flush=True)
    code = main([str(arg) for arg in args])
    if code != expected:
        sys.exit(f"Erwartet war Exit-Code {expected}, erhalten {code}")


shutil.rmtree(DEMO, ignore_errors=True)
REPO.mkdir(parents=True)
compose = REPO / "docker-compose.yml"
compose.write_text("services:\n  db:\n    environment:\n      POSTGRES_PASSWORD: ${DB_PASSWORD:-postgres}\n", "utf-8")
run(1, "scan", REPO)
compose.write_text(compose.read_text("utf-8").replace(":-postgres", ":?bitte setzen"), "utf-8")
run(0, "scan", REPO)
run(0, "init", REPO, "--out", INVENTORY)
text = INVENTORY.read_text("utf-8").replace('owner: ""', "owner: team-shop").replace('storage: ""', "storage: Docker Secret")
for days, code in ((200, 1), (10, 0)):
    INVENTORY.write_text(text.replace("null", str(date.today() - timedelta(days=days))), "utf-8")
    run(code, "check", "--inventory", INVENTORY, "--roles", ROOT / "catalog/roles.yaml")
(DEMO / "members.json").write_text(json.dumps({"sdlc-po": ["po@example.org"]}), "utf-8")
run(0, "review", "--roles", ROOT / "catalog/roles.yaml", "--members", DEMO / "members.json", "--out", DEMO / "review.md")
print("\nDemo in Ordnung")
