# Portcullis: Engineering- und Spezifikationsleitfaden

## Zweck und aktueller Stand

Portcullis ist ein Kommandozeilen-Werkzeug in Python (`src/portcullis/`) mit Tests und Demo. Die Specs beschreiben ein weiter gefasstes Zielbild. Was davon fehlt oder bewusst anders gelöst ist, steht im [README unter Grenzen](../README.md#grenzen).

## Regeln für den Code

- Python 3.12, so wenig Abhängigkeiten wie möglich. Fertige Werkzeuge aufrufen, nicht nachbauen.
- Neues Verhalten zuerst als Test. `pytest` und `python demo/run_demo.py` müssen grün sein.
- Fehlt ein Beleg, ist das Ergebnis „nicht belegt“, nie „in Ordnung“.
- Fremde Eingaben nie durch eine Shell geben, Geheimnisse und Personendaten nie ausgeben.
- Neue oder geänderte Ereignisse brauchen Schema und Fixture in `sdlc-contracts`.

## Verbindliche Dokumente

Lies die vier Dateien in [`specs/`](../specs/) gemeinsam:

1. [Vision und Abgrenzung](../specs/01-vision-und-abgrenzung.md) definiert Verantwortlichkeiten und Nicht-Ziele.
2. [Anforderungen](../specs/02-anforderungen.md) formuliert erwartete Identitäts- und Zugriffsanforderungen.
3. [Rollenkatalog und Schnittstellen](../specs/03-rollenkatalog-und-schnittstellen.md) enthält Rollen und Integrationsverträge.
4. [Architektur und Plan](../specs/04-architektur-und-plan.md) beschreibt den Entwurf und offene Arbeit.

Die [Projektübersicht](overview.svg) ist informativ; bei Unstimmigkeiten müssen die Specs geklärt werden.

## Änderungsablauf

1. Vor Änderungen alle vier Dokumente und relevante Nachbar-Specs lesen.
2. Für jede Rollen- oder Zugriffsänderung Akteur, Ressource, Aktion und Verantwortungsgrenze bestimmen.
3. Anforderungen, Rollenkatalog, Schnittstellen und Architektur synchronisieren; bestehende IDs und Begriffe erhalten.
4. Geheimnisse niemals in Beispielen oder Konfigurationen hinterlegen. Zugangsdaten, konkrete Nutzer und ausgeführte Authentifizierungsabläufe nicht erfinden.
5. Links prüfen, `pytest`, `python demo/run_demo.py` und `git diff --check` ausführen.

## Abgrenzung

Die [Demo](local-demo.md) zeigt, was lokal läuft. Portcullis spezifiziert Identität/Zugang/Geheimnisse; konkrete Laufzeitkontrollen müssen später im implementierenden Dienst verifiziert werden.

## Git-Historie und Pull Requests

Für freigegebene Historienbereinigungen gilt die lokale
[Checkliste](../.agents/skills/git-historienbereinigung/SKILL.md): Zugangsdaten zuerst
sperren oder rotieren, Referenzen und Sicherungen prüfen und GitHub-PR-Refs gesondert behandeln.
