# Portcullis: Engineering- und Spezifikationsleitfaden

## Zweck und aktueller Stand

Portcullis beschreibt Identität, Zugang und Geheimnisse in der SDLC-Plattform. Der [README-Status](../README.md) kennzeichnet das Repository als Spezifikationsentwurf; es gibt keine ausführbare Authentifizierungsanwendung. Rollen und Abläufe in den Specs sind deshalb nicht als vorhandene Berechtigungen zu verstehen.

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
5. Links prüfen und `git diff --check` ausführen; dieses Repo hat keine Laufzeit für Authentifizierungstests.

## Abgrenzung

Der [lokale Testumfang](local-demo.md) dokumentiert, dass derzeit kein lokales Konto oder Login bereitsteht. Portcullis spezifiziert Identität/Zugang/Geheimnisse; konkrete Laufzeitkontrollen müssen später im implementierenden Dienst verifiziert werden.

