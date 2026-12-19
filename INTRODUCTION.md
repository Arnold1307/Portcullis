# Einführung in Portcullis

Portcullis soll Identität und grobe App-Rollen über die SDLC-Kette vereinheitlichen. Feinrechte auf Daten und Objekten bleiben Aufgabe der jeweiligen Anwendung.

![Geplanter Portcullis-Ablauf](docs/overview.svg)

## Erste Schritte

1. Lies [Vision und Abgrenzung](specs/01-vision-und-abgrenzung.md), insbesondere die Rolle von Entra ID und die Grenzen zu Anwendungen und Aegis.
2. Die [Anforderungen](specs/02-anforderungen.md) erklären Dienstidentitäten, CI-Föderation, Geheimnisrotation und den Übergang von statischen Tokens.
3. Im [Rollenkatalog](specs/03-rollenkatalog-und-schnittstellen.md) stehen geplante Sender, Empfänger und App-Rollen; der [Umsetzungsplan](specs/04-architektur-und-plan.md) nennt Mandant und Meilensteine.

Es gibt hier derzeit nur Specs. Mock-IdP, Bibliotheken und Befehle wie `portcullis review` sind geplant und noch nicht verfügbar.

## Lokale Testdaten

Portcullis ist als Identitäts- und Zugriffskonvention geplant, nicht als
Anmeldedienst. Es gibt keine lokalen Benutzerkonten oder ausführbare Mock-IdP-
Tests; siehe [docs/local-demo.md](docs/local-demo.md).

## Engineering-Leitfaden und Agenten

- [Engineering- und Spezifikationsleitfaden](docs/engineering-guide.md)
- [Agent-Anweisungen](AGENTS.md)
- [Skills](.agents/skills/) und [Agents](.agents/agents/)
