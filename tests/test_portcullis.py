from datetime import date
from pathlib import Path

import pytest
import yaml

from portcullis import catalog, usage
from portcullis.cli import main

TODAY = date(2026, 12, 22)
ROOT = Path(__file__).resolve().parents[1]


def write(root, path, text):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def names(root):
    return [(use.name, use.default) for use in usage.scan(root)]


@pytest.mark.parametrize("path, text, expected", [
    ("docker-compose.yml", "p: ${DB_PASSWORD:-geheim}", [("DB_PASSWORD", True)]),
    ("docker-compose.yml", "p: ${DB_PASSWORD:?bitte setzen}", [("DB_PASSWORD", False)]),
    ("docker-compose.yml", "p: ${DB_PASSWORD}", [("DB_PASSWORD", False)]),
    ("docker-compose.yml", "p: ${DB_PASSWORD:-}", [("DB_PASSWORD", False)]),
    ("docker-compose.yml", "# p: ${DB_PASSWORD:-geheim}", []),
    ("docker-compose.yml", "p: ${DB_PASSWORD:-x} # portcullis:allow nur lokal", [("DB_PASSWORD", False)]),
    ("docker-compose.yml", "p: ${DB_PASSWORD:-x} # portcullis:allow", [("DB_PASSWORD", True)]),
    ("docker-compose.yml", "p: ${MAX_TOKENS:-100} ${TOKEN_TTL:-5}", []),
    ("src/main/resources/application.yml", "p: ${DB_PASSWORD:changeme}", [("DB_PASSWORD", True)]),
    ("src/main/resources/application.yml", "p: ${DB_PASSWORD:}", [("DB_PASSWORD", False)]),
    ("src/test/resources/application.yml", "p: ${DB_PASSWORD:test}", []),
    (".github/workflows/ci.yml", "t: ${{ secrets.DEPLOY_KEY }} ${{ secrets.GITHUB_TOKEN }}", [("DEPLOY_KEY", False)]),
    (".env.example", "API_KEY=\nPORT=1", [("API_KEY", False)]),
    ("README.md", "${DB_PASSWORD:-x}", [])])
def test_what_counts_as_a_secret(tmp_path, path, text, expected):
    write(tmp_path, path, text)
    assert names(tmp_path) == expected


def test_scan_never_prints_values(tmp_path, capsys):
    write(tmp_path, "docker-compose.yml", "p: ${DB_PASSWORD:-hunter2}")
    write(tmp_path, ".env.example", "API_KEY=sk-geheim")
    assert main(["scan", str(tmp_path)]) == 1
    output = capsys.readouterr().out
    assert "DB_PASSWORD" in output and "hunter2" not in output and "sk-geheim" not in output


def inventory(root, **changes):
    item = {"owner": "team", "storage": "GitHub Environment", "rotation_days": 90,
            "last_rotated": date(2026, 12, 1), **changes}
    return write(root, "secrets.yaml", yaml.safe_dump({"secrets": {"API_KEY": item}}))


def test_inventory_is_compared_in_both_directions(tmp_path, capsys):
    write(tmp_path, "r/.env.example", "NEW_TOKEN=\n")
    path = inventory(tmp_path)
    assert main(["scan", str(tmp_path / "r"), "--inventory", str(path)]) == 1
    output = capsys.readouterr().out
    assert "NOT_IN_INVENTORY r/.env.example:1: NEW_TOKEN" in output and "API_KEY steht im Inventar" in output


@pytest.mark.parametrize("changes, expected", [
    ({}, []), ({"last_rotated": date(2026, 9, 1)}, ["error"]), ({"last_rotated": date(2026, 9, 25)}, ["warning"]),
    ({"last_rotated": None}, ["error"]), ({"owner": ""}, ["error"])])
def test_rotation(tmp_path, changes, expected):
    items = catalog.secrets(inventory(tmp_path, **changes))
    assert [level for level, _ in catalog.secret_problems(items, TODAY)] == expected


def test_values_in_the_inventory_are_refused(tmp_path):
    with pytest.raises(ValueError, match="enthält einen Wert") as error:
        catalog.secrets(inventory(tmp_path, value="hunter2"))
    assert "hunter2" not in str(error.value)


def test_init_prepares_an_inventory_that_still_needs_owners(tmp_path):
    write(tmp_path, "r/.env.example", "API_KEY=\n")
    path = tmp_path / "catalog/secrets.yaml"
    assert main(["init", str(tmp_path / "r"), "--out", str(path)]) == 0
    assert main(["init", str(tmp_path / "r"), "--out", str(path)]) == 2
    assert main(["check", "--inventory", str(path), "--roles", "fehlt"]) == 1
    assert main(["owner", "API_KEY", "--inventory", str(path)]) == 1


def test_shipped_role_catalog_is_consistent():
    assert catalog.role_problems(catalog.read(ROOT / "catalog/roles.yaml")) == []


@pytest.mark.parametrize("change, message", [
    (lambda d: d["apps"]["actor-agent"].update(responsibilities=["security"]), "ist ein Agent"),
    (lambda d: d["apps"]["actor"]["app_roles"].append("alles.duerfen"), "unbekannte App-Rolle"),
    (lambda d: d["app_roles"].update({"neu.lesen": {"receiver": "x"}}), "nutzt niemand"),
    (lambda d: d["responsibilities"]["po"].update(group="sdlc-security"), "steht für")])
def test_role_rules(change, message):
    data = catalog.read(ROOT / "catalog/roles.yaml")
    change(data)
    [problem] = catalog.role_problems(data)
    assert message in problem


def test_review_lists_people_services_and_vacancies():
    text = catalog.review(catalog.read(ROOT / "catalog/roles.yaml"), {"sdlc-po": ["b@example.org", "a@example.org"]}, TODAY)
    assert text.index("a@example.org") < text.index("b@example.org")
    assert "unbesetzt" in text and "- [ ] tidemark: events.read.all" in text and "2027-01-05" in text
