# Portcullis 01: Vision und Abgrenzung

> Umsetzungsstand 22.12.2026: Diese Spec beschreibt das Zielbild. Version 0.1.0 setzt einen Teil davon als Kommandozeile um, siehe [README](../README.md#grenzen).

Status: Entwurf · 12.12.2026 · Löst WS-04 ab (A-1 bis A-8) und `docs/dienstidentitaeten.md`; übernimmt Übersicht 7.2 „Geheimnisse“

## Problem

1. **Vier Anmeldeverfahren** nebeneinander (WS-04): Entra, OAuth2 je Projekt, eigene JWT-Lösungen, eigene Benutzerdatenbanken.
2. **Ein Geheimnis für alle Dienste.** `X-Company-Mcp-Token` wird von allen Absendern geteilt (`ServiceTokenGuard`). Der Absender ist im Audit nicht erkennbar, Rotation erfordert gleichzeitige Umstellung aller, ein Verlust betrifft alle.
3. **Statische Geheimnisse in der CI.** Foundry, Slipway und Keystone brauchen Zugang zu company-mcp, Registry und Servern. Heute sind dafür statische Secrets je GitHub-Environment vorgesehen.
4. **Zehn neue Projekte** würden Anmeldung zehnmal einzeln bauen, wenn es keine gemeinsame Bibliothek gibt (WS-04 A-8).
5. **Keine Rezertifizierung.** Niemand prüft, ob Rechte noch gebraucht werden. Der Rollen-Vorschlag (Spec 20-rollen) ist nicht in Gruppen abgebildet.
6. **Alertmanager ohne Identität** (offene Entscheidung O6 in `dienstidentitaeten.md`).

## Ziel

Ein Login für alle Oberflächen, eine eigene kurzlebige Identität je Dienst und je Pipeline mit minimalen App-Rollen, keine statischen Geheimnisse in der CI, und eine vierteljährlich bestätigte Rechtevergabe. Jedes Projekt nutzt dieselbe Bibliothek und denselben Rollenkatalog.

## Nutzer

| Rolle | Nutzen |
|---|---|
| Alle Menschen | ein Login, Rollen aus Gruppen |
| Projektteams | Anmeldung per Abhängigkeit statt Eigenbau |
| Plattform / Security | ein Rollenkatalog, Rotation, Widerruf je Dienst |
| Auditor | Audit nennt die App bzw. Person; Rezertifizierungsprotokolle |

## Abgrenzung

| Nachbar | Grenze |
|---|---|
| Alle Anwendungen | Portcullis liefert Authentifizierung und grobe Rollen. Daten- und Objektrechte (`AccessScope` in company-brain, Projektrollen in SpecLab, Mandanten in company-mcp) bleiben in den Anwendungen. |
| Aegis | Aegis findet geleakte Geheimnisse und legt über ACTOR eine Rotationsaufgabe für den Besitzer laut Portcullis-Inventar an; Portcullis legt Regeln, Inventar und Widerrufsweg fest. |
| Foundry / Slipway | nutzen CI-Föderation; Deploy-Zugang zu Servern (SSH) bleibt bis zur Föderation ein Environment-Secret, von Portcullis verwaltet und rotiert. |
| company-brain | GitLab-Zugriff über das PAT der Person bleibt eigener Schritt (WS-04 Risiken). |
| Sentinel | Bereitschaftspläne nutzen Portcullis-Identitäten. |

## Recherche: Stand der Praxis

| Praxis / Quelle | Erkenntnis | Übernahme |
|---|---|---|
| OAuth2 Client Credentials mit App-Rollen (Entra) | Dienstidentität je App, Rollen im `roles`-Claim | Ja (WS-04 A-3) |
| Workload Identity Federation (OWASP Cheat Sheet, IETF WIMSE) | gespeichertes Geheimnis durch Token-Tausch ersetzen; `id-token: write` nur für Jobs, die es brauchen; `iss`, `aud`, `repository`, `ref`, `workflow_ref` prüfen; Audit der Tausch-Ereignisse | Ja für GitHub und GitLab |
| SPIFFE / SPIRE | Workload-Identität für Dienste ohne Cloud-IdP | nicht jetzt; Option bei Kubernetes (Slipway Stufe 2) |
| OAuth 2.0 Token Exchange (RFC 8693) | Weitergabe mit `act`-Claim (Dienst handelt im Auftrag) | für Agenten im Auftrag einer Person (ACTOR → company-mcp) in M3 prüfen |
| Mock-OIDC (navikt/mock-oauth2-server) | gleiche Claims lokal ohne Mandant | Ja (WS-04 A-7) |
| Zugriffs-Rezertifizierung | regelmäßige Bestätigung durch Verantwortliche, Entzug bei Nicht-Bestätigung | Ja, vierteljährlich |

Quellen: [OWASP – Workload Identity Federation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.html), [IETF WIMSE – Workload Identity Practices](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-workload-identity-practices-07), [Microsoft – GitHub Actions Federation](https://microsoft.github.io/identity-spiffe/platform-learnings/GitHub-Actions-Federation/), [Zero-Trust CI/CD mit SPIFFE (arXiv)](https://arxiv.org/html/2504.14760v1).

## Nicht-Ziele

- Kein eigener IdP, kein Keycloak (WS-04).
- Keine Feinrechte auf Datensatzebene über Entra.
- Kein Passwort-Manager für Menschen.
