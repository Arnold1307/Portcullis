# Portcullis – Geheimnisse und Rollen

> **Findet Standardpasswörter und vergessene Geheimnisse und zeigt dabei nie einen Wert an.**

Kaum ein Team weiß, welche Geheimnisse es braucht, wem sie gehören und wann sie zuletzt erneuert wurden. Portcullis liest Workflows, Compose- und Spring-Dateien, vergleicht sie mit einem Inventar und meldet überfällige Rotationen.

Status: **erste Version (0.1.0)**, Kommandozeile und GitHub Action, noch ohne Einsatz in einem fremden Team · Querschnitt der SDLC-Kette · MIT

## So sieht es aus

![Portcullis-Demo: Standardpasswort gefunden, Rotation überfällig](docs/screenshots/demo.png)

**Was du siehst:** `scan` findet ein Standardpasswort und nennt Datei und Zeile, aber nie den Wert. Nach der Korrektur entsteht ein Inventar, und `check` meldet eine überfällige Rotation. Alle Daten sind erfunden.

## In zwei Minuten ausprobieren

Braucht Python 3.12 oder neuer. Kein Server, kein Konto.

```bash
git clone https://github.com/Arnold1307/Portcullis.git && cd Portcullis
pip install -e ".[test]"
python demo/run_demo.py     # erfundene Daten, Ergebnis in out/demo
```

Im eigenen Repo:

```bash
portcullis scan .
```

## Befehle

| Befehl | Zweck |
|---|---|
| `portcullis scan <repos…> [--inventory …]` | benötigte Geheimnisse, Standardpasswörter und Abweichungen zum Inventar |
| `portcullis init <repos…>` | Inventar aus den Funden vorbereiten |
| `portcullis check` | Rotation und Rollenkatalog prüfen; Agenten dürfen keine Freigaberolle haben |
| `portcullis owner <NAME>` | Wem gehört dieses Geheimnis? |
| `portcullis review --members …` | Liste zur Bestätigung aller Zugriffe |

Exit-Codes: `0` in Ordnung, `1` Befund, `2` Fehler im Aufruf oder in einer Datei.

**Nachgewiesen:** Auf den eigenen Repos fand `scan` 37 Zeilen mit Standardwerten. ACTOR, company-mcp und ai-learning lehnen ihre Standardwerte im Produktivprofil ab.

## In GitHub Actions

```yaml
permissions: { contents: read }
steps:
  - uses: actions/checkout@v7
  - uses: Arnold1307/Portcullis@main     # für den Betrieb auf einen Commit festlegen
    with:
      args: scan .
```

## Grenzen

- Sucht Namen und Standardwerte, keine Geheimnisse im Code. Dafür gibt es Gitleaks, zum Beispiel über `aegis scan`.
- Kein Login-Server und keine Bibliotheken für Dienstidentitäten, anders als in den Specs.
- Der Rollenkatalog in `catalog/roles.yaml` ist ein Vorschlag und noch nicht freigegeben.
- Ein gewollter lokaler Standardwert braucht am Zeilenende `# portcullis:allow <Grund>`.

## Mitwirken und Sicherheit

- **`main` ist geschützt.** Nur der Inhaber `Arnold1307` kann dort pushen oder Pull Requests mergen. Force-Push und Löschen von `main` sind für alle gesperrt.
- **Änderungen von anderen** laufen über einen eigenen Branch oder Fork und einen Pull Request. Zuständig für das Review ist laut [CODEOWNERS](.github/CODEOWNERS) der Inhaber.
- **Keine Geheimnisse ins Repo.** `.env`-Dateien und private Schlüssel sind per `.gitignore` ausgeschlossen; Secret Scanning mit Push Protection ist eingeschaltet.
- **Sicherheitslücken** bitte vertraulich melden: [SECURITY.md](SECURITY.md).

## Mehr

- [Einführung](INTRODUCTION.md) und [Demo im Detail](docs/local-demo.md)
- [Engineering-Leitfaden](docs/engineering-guide.md) und [Agent-Anweisungen](AGENTS.md)
- [Zielbild als Grafik](docs/overview.svg). Es zeigt mehr, als heute umgesetzt ist.
- Specs: [01](specs/01-vision-und-abgrenzung.md), [02](specs/02-anforderungen.md), [03](specs/03-rollenkatalog-und-schnittstellen.md), [04](specs/04-architektur-und-plan.md). Sie beschreiben das Ziel; bei Abweichungen gilt der Code und der Abschnitt „Grenzen“.
- Alle Werkzeuge zusammen: `python chain-demo/run.py` in [sdlc-plattform](https://github.com/Arnold1307/sdlc-plattform)
