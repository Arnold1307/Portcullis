# Portcullis 03: Rollenkatalog und Schnittstellen

> Umsetzungsstand 22.12.2026: Diese Spec beschreibt das Zielbild. Version 0.1.0 setzt einen Teil davon als Kommandozeile um, siehe [README](../README.md#grenzen).

Status: Entwurf · 12.12.2026 · Erweitert die Tabelle aus WS-04 A-3 um die Phasenprojekte

## App-Rollen (Dienste und Pipelines)

| App-Rolle | Empfänger (prüft) | Absender | Ersetzt / Bemerkung |
|---|---|---|---|
| `events.write` | company-mcp Ereignisspeicher | alle Dienste und Pipelines, die Ereignisse senden | geteiltes `X-Company-Mcp-Token` |
| `events.read` | company-mcp Ereignis-Feed (mit Typfilter) | Lodestar, Keystone, ACTOR, Sentinel, Phoenix, Aegis, Slipway, Tidemark, SpecLab, ai-learning, company-brain | neu; Übergangsscope in company-mcp |
| `events.read.all` | company-mcp Ereignis-Feed (alle Ereignistypen) | Tidemark, Auditor | neu; Übergangsscope in company-mcp |
| `llm.invoke` | company-mcp Gateway | alle Dienste mit Modellaufrufen | geteiltes Token |
| `ledger.write` | company-mcp | Agenten-Laufzeit | Token `POST /analytics/kosten` |
| `spec.import` | ACTOR, ai-learning, Prüfstand | SpecLab | ACTOR-Token Spec-Import |
| `handoff.write` | ACTOR | Prüfstand, Phoenix (Maßnahmen), Keystone (Erinnerungen), Aegis (Rotationsaufgaben) | ACTOR-Token Handoff |
| `release.gate.read` | SpecLab Gate-3-API `GET /api/releases/{version}/gates/3` | Slipway-Workflow (föderiert) | `SPECLAB_TOKEN` in `deploy.yml` |
| `idea.submit` | Lodestar | Phoenix (optional), externe Formulare | neu |
| `idea.handoff` | SpecLab | Lodestar | neu |
| `rule.propose` | company-mcp `ruleproposal` | Prüfstand | Service-Token Regelvorschläge |
| `wiki.update` | company-brain | Golden Path, ACTOR | `X-Company-Brain-Token` |
| `review.request` | company-brain `/api/reviews/merge-request` | Prüfstand | `X-Company-Brain-Token` |
| `design.publish` | company-mcp (über `events.write`) | Keystone-Action | enthalten in `events.write`, eigene App für Audit |
| `build.publish` | Registry, company-mcp | Foundry-Bau-Workflow (nur `main`, föderiert) | Registry-Token |
| `tests.write` / `tests.read` | Crucible-Ergebnisdienst | Crucible-CLI / Prüfstand, ACTOR, Slipway | neu |
| `security.write` / `security.read` | Aegis-Befunddienst | Aegis-CLI / Slipway, Prüfstand | neu |
| `deploy.execute` | Zielumgebung (Deploy-Agent) | Slipway-Workflow (föderiert, je Umgebung) | `DEPLOY_SSH_KEY` (Übergang) |
| `ops.read` | Sentinel (Fehlerbudget, SLO-Bericht) | Slipway, Tidemark | neu |
| `alert.forward` | Sentinel-Router | Alertmanager | O6 aus `dienstidentitaeten.md`: Alertmanager nutzt bis auf Weiteres ein File-Secret-Header-Token, der Router hat eine eigene App |
| `incident.open` / `incident.read` | Phoenix | Sentinel-Router, Aegis / Sentinel, Tidemark | neu |
| `incident.close` | company-mcp `POST /api/v1/incidents/closed` und `confirm-spec` | Phoenix | geteiltes Token am vorhandenen WS-10-Empfänger |
| `catalog.sync` | company-mcp | entfällt (KANON archiviert) | löschen |

## Menschliche Rollen → Gruppen (Auszug `roles.yaml`)

```yaml
responsibilities:
  portfolio:        { group: sdlc-portfolio,  apps: { lodestar: PORTFOLIO } }
  po:               { group: sdlc-po,         apps: { speclab: PO, lodestar: PO } }
  architektur:      { group: sdlc-architektur, apps: { git: CODEOWNERS:architektur } }
  security:         { group: sdlc-security,   apps: { git: CODEOWNERS:security, company-mcp: CURATOR } }
  release_manager:  { group: sdlc-release,    apps: { speclab: RELEASE_MANAGER, git: CODEOWNERS:release } }
  betrieb:          { group: sdlc-betrieb,    apps: { phoenix: RESPONDER, grafana: Editor } }
  auditor:          { group: sdlc-auditor,    apps: { company-mcp: AUDITOR, phoenix: READER, lodestar: AUDITOR } }
```

CODEOWNERS-Gruppen (`architektur`, `security`, `release`) werden aus denselben Entra-Gruppen über Git-Host-Teams gespiegelt (Synchronisation als Job, M3).

## Bibliotheken

| Artefakt | Inhalt | Verteilung |
|---|---|---|
| `de.sdlc:sdlc-security` | Autokonfiguration, `@RequiresAppRole`, Client-Credentials-Client, Gruppenabbildung, Fail-fast | Maven (GitHub Packages), versioniert per SemVer |
| `sdlc_auth` | Token holen/prüfen, FastAPI-Abhängigkeit, Föderation | PyPI-intern bzw. Git-Abhängigkeit |
| `templates/github-federation.yml` | Job-Ausschnitt mit `id-token: write` und Tausch | in Foundry eingebunden |

## Ereignisse

| Typ | Richtung | Payload |
|---|---|---|
| `access.review_completed` | produziert | `application`, `period`, `reviewed`, `confirmed`, `removed`, `reviewer` |
Portcullis ist kein laufender Dienst und nimmt keine Übergaben an. Rotationsaufgaben aus Aegis laufen als ACTOR-Aufgabe an den Besitzer aus `catalog/secrets.yaml`; Portcullis stellt dafür das Inventar bereit (`portcullis secrets owner <name>` bzw. die Datei).

## Änderungen bei Nachbarn

Alle Projekte ersetzen eigene Token-Prüfungen durch die Bibliotheken. Reihenfolge der Umstellung: company-mcp (Empfänger der meisten Aufrufe) → Absender je nach Phasenprojekt-Einführung. `ServiceTokenGuard` bleibt im Übergang hinter `SDLC_LEGACY_SERVICE_TOKEN_ENABLED`.
