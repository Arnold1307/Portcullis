# Pforte 03: Rollenkatalog und Schnittstellen

Status: Entwurf · 12.12.2026 · Erweitert die Tabelle aus WS-04 A-3 um die Phasenprojekte

## App-Rollen (Dienste und Pipelines)

| App-Rolle | Empfänger (prüft) | Absender | Ersetzt / Bemerkung |
|---|---|---|---|
| `events.write` | company-mcp Ereignisspeicher | alle Dienste und Pipelines, die Ereignisse senden | geteiltes `X-Company-Mcp-Token` |
| `events.read` | company-mcp Ereignis-Feed (neu) | Radar, Bauplan, ACTOR, Leitstand, Einsatz, Schild, Rampe, Pegel, SpecLab, ai-learning, company-brain | neu |
| `llm.invoke` | company-mcp Gateway | alle Dienste mit Modellaufrufen | geteiltes Token |
| `ledger.write` | company-mcp | Agenten-Laufzeit | Token `POST /analytics/kosten` |
| `spec.import` | ACTOR, ai-learning, Prüfstand | SpecLab | ACTOR-Token Spec-Import |
| `handoff.write` | ACTOR | Prüfstand, Einsatz (Maßnahmen), Bauplan (Erinnerungen), Schild (Rotationsaufgaben) | ACTOR-Token Handoff |
| `release.gate.read` | SpecLab Gate-3-API `GET /api/releases/{version}/gates/3` | Rampe-Workflow (föderiert) | `SPECLAB_TOKEN` in `deploy.yml` |
| `idea.submit` | Radar | Einsatz (optional), externe Formulare | neu |
| `idea.handoff` | SpecLab | Radar | neu |
| `rule.propose` | company-mcp `ruleproposal` | Prüfstand | Service-Token Regelvorschläge |
| `wiki.update` | company-brain | Golden Path, ACTOR | `X-Company-Brain-Token` |
| `review.request` | company-brain `/api/reviews/merge-request` | Prüfstand | `X-Company-Brain-Token` |
| `design.publish` | company-mcp (über `events.write`) | Bauplan-Action | enthalten in `events.write`, eigene App für Audit |
| `build.publish` | Registry, company-mcp | Werkbank-Bau-Workflow (nur `main`, föderiert) | Registry-Token |
| `tests.write` / `tests.read` | Testfeld-Ergebnisdienst | Testfeld-CLI / Prüfstand, ACTOR, Rampe | neu |
| `security.write` / `security.read` | Schild-Befunddienst | Schild-CLI / Rampe, Prüfstand | neu |
| `deploy.execute` | Zielumgebung (Deploy-Agent) | Rampe-Workflow (föderiert, je Umgebung) | `DEPLOY_SSH_KEY` (Übergang) |
| `ops.read` | Leitstand (Fehlerbudget, SLO-Bericht) | Rampe, Pegel | neu |
| `alert.forward` | Leitstand-Router | Alertmanager | O6 aus `dienstidentitaeten.md`: Alertmanager nutzt bis auf Weiteres ein File-Secret-Header-Token, der Router hat eine eigene App |
| `incident.open` / `incident.read` | Einsatz | Leitstand-Router, Schild / Leitstand, Pegel | neu |
| `incident.close` | company-mcp `POST /api/v1/incidents/closed` und `confirm-spec` | Einsatz | geteiltes Token am vorhandenen WS-10-Empfänger |
| `catalog.sync` | company-mcp | entfällt (KANON archiviert) | löschen |

## Menschliche Rollen → Gruppen (Auszug `roles.yaml`)

```yaml
responsibilities:
  portfolio:        { group: sdlc-portfolio,  apps: { radar: PORTFOLIO } }
  po:               { group: sdlc-po,         apps: { speclab: PO, radar: PO } }
  architektur:      { group: sdlc-architektur, apps: { git: CODEOWNERS:architektur } }
  security:         { group: sdlc-security,   apps: { git: CODEOWNERS:security, company-mcp: CURATOR } }
  release_manager:  { group: sdlc-release,    apps: { speclab: RELEASE_MANAGER, git: CODEOWNERS:release } }
  betrieb:          { group: sdlc-betrieb,    apps: { einsatz: RESPONDER, grafana: Editor } }
  auditor:          { group: sdlc-auditor,    apps: { company-mcp: AUDITOR, einsatz: READER, radar: AUDITOR } }
```

CODEOWNERS-Gruppen (`architektur`, `security`, `release`) werden aus denselben Entra-Gruppen über Git-Host-Teams gespiegelt (Synchronisation als Job, M3).

## Bibliotheken

| Artefakt | Inhalt | Verteilung |
|---|---|---|
| `de.sdlc:sdlc-security` | Autokonfiguration, `@RequiresAppRole`, Client-Credentials-Client, Gruppenabbildung, Fail-fast | Maven (GitHub Packages), versioniert per SemVer |
| `sdlc_auth` | Token holen/prüfen, FastAPI-Abhängigkeit, Föderation | PyPI-intern bzw. Git-Abhängigkeit |
| `templates/github-federation.yml` | Job-Ausschnitt mit `id-token: write` und Tausch | in Werkbank eingebunden |

## Ereignisse

| Typ | Richtung | Payload |
|---|---|---|
| `access.review_completed` | produziert | `application`, `period`, `reviewed`, `confirmed`, `removed`, `reviewer` |
Pforte ist kein laufender Dienst und nimmt keine Übergaben an. Rotationsaufgaben aus Schild laufen als ACTOR-Aufgabe an den Besitzer aus `catalog/secrets.yaml`; Pforte stellt dafür das Inventar bereit (`pforte secrets owner <name>` bzw. die Datei).

## Änderungen bei Nachbarn

Alle Projekte ersetzen eigene Token-Prüfungen durch die Bibliotheken. Reihenfolge der Umstellung: company-mcp (Empfänger der meisten Aufrufe) → Absender je nach Phasenprojekt-Einführung. `ServiceTokenGuard` bleibt im Übergang hinter `SDLC_LEGACY_SERVICE_TOKEN_ENABLED`.
