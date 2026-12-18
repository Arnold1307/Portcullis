# Portcullis – Identität, Zugang und Geheimnisse

> **Name:** Fallgatter der Burg: entscheidet, wer und was hereinkommt. (Arbeitstitel bis 12.12.2026: Pforte)

> Status: **Entwurf** (Specs zur Freigabe, kein Code) · Querschnitt der SDLC-Kette · Angelegt 12.12.2026 · Herkunft: WS-04, `sdlc-plattform/docs/dienstidentitaeten.md`, Übersicht 7.2 „Geheimnisse“ · Entscheidung: `sdlc-plattform/adr/ADR-005-phasenprojekte.md`

## In einfachen Worten

Die Portcullis regelt, wer in der Kette was darf. Menschen melden sich einmal an (Single Sign-on über Entra ID) und haben überall die Rollen aus ihren Gruppen. Jeder Dienst und jede CI-Pipeline hat eine eigene, zeitlich begrenzte Identität statt eines gemeinsamen, ewig gültigen Tokens. Geheimnisse werden rotiert, und Rechte werden regelmäßig überprüft. Die Portcullis ist kein eigener Login-Server. Sie liefert die Konfiguration, die Bibliotheken und die Prüfungen, damit jedes Projekt Anmeldung gleich und richtig macht.

**Beispiel:** Slipway will `release.deployed` an company-mcp senden. Statt des geteilten `X-Company-Mcp-Token` holt sie per Client Credentials ein Token für die App „Slipway“ mit der Rolle `events.write`, gültig 60 Minuten. company-mcp prüft Signatur, Ablauf und Rolle und schreibt „App Slipway“ ins Audit. In der CI tauscht der Foundry-Workflow sein GitHub-OIDC-Token gegen ein solches Token. Dafür liegt kein Geheimnis im Repo.

Für Beobachter gelten zusätzlich die getrennten Rollen `events.read` (mit Typfilter) und `events.read.all` (ungefilterter Feed, nur Tidemark/Auditor). Als Übergang sind diese beiden Scopes am 18.12. lokal in company-mcp-Service-Tokens hinterlegt; das ist keine Portcullis-/OIDC-Implementierung und ersetzt weder Entra-App-Registrierungen noch CI-Föderation.

## Was die Portcullis macht und was nicht

| Macht | Macht nicht |
|---|---|
| Rollenkatalog der Kette (Mensch und Dienst) als Code, Abbildung Entra-Gruppen → Anwendungsrollen | Eigenes Benutzerverzeichnis oder eigener Identity Provider (kein Keycloak, WS-04) |
| App-Registrierungen und App-Rollen als Infrastruktur-Code (OpenTofu, Provider `azuread`) | Feinrechte in Anwendungen (bleiben dort: `AccessScope`, Projektrollen) |
| Bibliotheken: Spring-Starter `sdlc-security`, Python-Paket `sdlc_auth` | Netzwerk-Sicherheit, Firewall |
| CI-Föderation (GitHub/GitLab OIDC → Entra, ohne Geheimnis) | Scans nach geleakten Geheimnissen (Aegis) |
| Geheimnis-Konvention, Inventar mit Besitzern, Rotation, Widerruf | |
| Mock-IdP für lokal und Golden Path; Fail-fast gegen lokales Login in Produktion | |
| Rezertifizierung der Zugriffe (vierteljährlich), `access.review_completed` | |

## Stellung in der Kette

Portcullis steht nicht in der Reihenfolge, sie trägt alle Übergaben: Jeder Pfeil im Kettenbild (`sdlc-plattform/docs/sdlc-kette.md`) ist ein Aufruf mit einer Portcullis-Identität und einer App-Rolle.

## Specs

| Datei | Inhalt |
|---|---|
| [specs/01-vision-und-abgrenzung.md](specs/01-vision-und-abgrenzung.md) | Problem, Ziel, Abgrenzung, Recherche |
| [specs/02-anforderungen.md](specs/02-anforderungen.md) | Anforderungen und Akzeptanzkriterien |
| [specs/03-rollenkatalog-und-schnittstellen.md](specs/03-rollenkatalog-und-schnittstellen.md) | App-Rollen aller Projekte, Bibliotheken, Ereignisse |
| [specs/04-architektur-und-plan.md](specs/04-architektur-und-plan.md) | Aufbau, Werkzeuge, Meilensteine, Risiken |

## Geplanter Stack

Java 21-kompatibler Spring-Boot-4.1-Starter (`de.sdlc:sdlc-security`), Python-Paket `sdlc_auth`, OpenTofu mit `azuread`-Provider, `ghcr.io/navikt/mock-oauth2-server` für lokal, Secret-Speicher: GitHub Environments und auf Servern Docker Secrets bzw. Azure Key Vault.

## Stand

Nur Specs. Voraussetzung: Entra-Mandant (offen seit WS-04). Bis dahin läuft alles gegen den Mock-IdP.
