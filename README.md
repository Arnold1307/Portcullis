# Portcullis – Identität, Zugang und Geheimnisse

> **Status: Entwurf.** Die Specs warten auf Freigabe; dieses Repository enthält noch keinen Code. Portcullis ist ein Querschnitt der SDLC-Kette.

> **Lokale Testkonten:** Nicht anwendbar: Portcullis ist als Identitaets- und
> Zugriffskonvention, nicht als Login-Server geplant. Es gibt noch keine
> ausfuehrbare Anwendung oder Login-Seite.
> [Lokaler Testdaten- und Funktionsumfang](docs/local-demo.md).

Portcullis soll gemeinsame Identitäts- und Zugriffskonventionen für Menschen, Dienste und CI bereitstellen: Rollen als Code, kurzlebige Dienstidentitäten, Föderation und Regeln für Geheimnisse. Entra ID ist als Identity Provider vorgesehen; Portcullis ist kein eigener Login-Server.

![Geplanter Portcullis-Ablauf](docs/overview.svg)

## Geplanter Umfang

- Rollen und App-Registrierungen verwalten sowie Java- und Python-Integrationen bereitstellen.
- CI-Identitäten föderieren; Geheimnisse inventarisieren, rotieren und Zugriffe regelmäßig überprüfen.
- Einen Mock-IdP für lokale Entwicklung und den Golden Path bereitstellen.

Geplant sind ein Spring-Boot-4.1-Starter, `sdlc_auth`, OpenTofu und ein Mock-OIDC-Server. Der Entra-Mandant ist eine offene Voraussetzung; der Mock ist geplant, nicht in diesem Repository vorhanden. Die am 18.12. lokal in company-mcp hinterlegten Übergangsscopes `events.read` und `events.read.all` sind keine Portcullis- oder OIDC-Implementierung.

## Einstieg und Dokumentation

- [Einführung und Onboarding](INTRODUCTION.md)
- [Vision und Abgrenzung](specs/01-vision-und-abgrenzung.md)
- [Anforderungen und Akzeptanzkriterien](specs/02-anforderungen.md)
- [Rollenkatalog und Schnittstellen](specs/03-rollenkatalog-und-schnittstellen.md)
- [Architektur und Umsetzungsplan](specs/04-architektur-und-plan.md)

## Engineering-Leitfaden und Agenten

- [Engineering- und Spezifikationsleitfaden](docs/engineering-guide.md)
- [Agent-Anweisungen](AGENTS.md)
- [Skills](.agents/skills/) und [Agents](.agents/agents/)
