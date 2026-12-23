# Portcullis 04: Architektur und Umsetzungsplan

> Umsetzungsstand 22.12.2026: Diese Spec beschreibt das Zielbild. Version 0.1.0 setzt einen Teil davon als Kommandozeile um, siehe [README](../README.md#grenzen).

Status: Entwurf · 12.12.2026

[Übersicht des geplanten Identitätsmodells](../docs/overview.svg)

## Bauen oder einbinden

| Baustein | Entscheidung |
|---|---|
| Identity Provider | Entra ID (Entscheidung E5); kein Keycloak |
| App-Registrierungen, Rollen, föderierte Anmeldeinformationen | OpenTofu mit Provider `azuread`, Zustand im verschlüsselten Remote-Backend |
| Spring-Integration | Spring Security OAuth2 Resource Server/Client, eigener dünner Starter |
| Python-Integration | `msal`/`authlib` + PyJWT, dünnes Paket |
| Lokaler IdP | `ghcr.io/navikt/mock-oauth2-server` |
| Secret-Speicher | GitHub Environments (CI), Docker Secrets (Compose-Server), Azure Key Vault (bei Azure-Betrieb) |
| Rezertifizierung | Entra Access Reviews, falls lizenziert; sonst eigener Bericht `portcullis review` über Microsoft Graph |

## Aufbau

```
portcullis/
  catalog/roles.yaml, catalog/apps.yaml, catalog/secrets.yaml
  infra/                    # OpenTofu: Apps, App-Rollen, Gruppen, föderierte Credentials
  java/sdlc-security/       # Spring-Boot-Starter + Tests
  python/sdlc_auth/         # Paket + Tests
  mock-idp/compose.yml, mock-idp/config.json
  src/portcullis/               # CLI: check (Katalog), secrets check, review, render (Tofu-Variablen aus Katalog)
  templates/                # github-federation.yml, gitlab-federation.yml
```

Der Katalog ist die Quelle. `portcullis render` erzeugt daraus die OpenTofu-Variablen und die Mock-IdP-Konfiguration, damit lokal und Entra dieselben Rollen haben.

## Meilensteine

| M | Inhalt | Fertig, wenn |
|---|---|---|
| M0 | Specs frei, Rollenkatalog mit Spec 20-rollen abgestimmt, Repo | Katalog von Security und Portfolio freigegeben |
| M1 | Mock-IdP, `sdlc-security` und `sdlc_auth` gegen Mock, company-mcp als erster Empfänger mit `events.write`/`events.read`; je Absender ein eigenes statisches Token als Zwischenschritt | AK-2, AK-3, AK-4 grün gegen Mock im Golden Path |
| M2 | Entra-Mandant, OpenTofu für Apps und Rollen, CI-Föderation für Foundry und Slipway | AK-5, AK-6 grün; keine statischen Geheimnisse mehr in Foundry-Workflows |
| M3 | SSO für alle Oberflächen, Gruppen-Synchronisation zu Git-Teams, Rezertifizierung, Token-Exchange für Agenten, Legacy-Tokens aus | AK-1, AK-7 grün; `SDLC_LEGACY_SERVICE_TOKEN_ENABLED=false` überall |

## Abhängigkeiten

- Entra-Mandant und Berechtigung zum Anlegen von App-Registrierungen (offen seit WS-04).
- company-mcp: Ereignis-Feed mit `events.read`; Umstellung `ServiceTokenGuard`.
- Alle Projekte: Einbau der Bibliotheken (je Projekt kleiner PR).

## Risiken

| Risiko | Gegenmaßnahme |
|---|---|
| Entra-Mandant kommt nicht | M1 vollständig mit Mock-IdP und je-Absender-Tokens; das beseitigt schon das geteilte Geheimnis |
| Zentraler Ausfall von Entra stoppt alle Übergaben | Token-Cache bis Ablauf; Outbox beim Absender hält Ereignisse; Golden Path bleibt mit Mock lauffähig |
| Mandantenfähigkeit company-mcp | Mandant aus `tid`-Claim oder Gruppe – Entscheidung in M1 (WS-04 Risiken) |
| Bibliothek wird Engpass für alle Releases | kleine API, SemVer, Abwärtskompatibilität je Major, eigene Tests gegen Mock und Entra |
