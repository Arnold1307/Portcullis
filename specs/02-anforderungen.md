# Portcullis 02: Anforderungen und Akzeptanzkriterien

> Umsetzungsstand 22.12.2026: Diese Spec beschreibt das Zielbild. Version 0.1.0 setzt einen Teil davon als Kommandozeile um, siehe [README](../README.md#grenzen).

Status: Entwurf · 12.12.2026

## Anforderungen

- **A-1 Benutzeranmeldung.** Alle Web-Oberflächen (SpecLab, ACTOR, company-brain, company-mcp, ai-learning, Lodestar, Phoenix, Grafana) melden über OIDC Authorization Code + PKCE bei Entra ID an (WS-04 A-1). Lokale Konten nur im Profil `dev` oder mit `SDLC_LOCAL_LOGIN=true`; in den Profilen `production`/`production`/`kubernetes` bricht der Start ab (Fail-fast, Muster `DatabasePasswordGuard`).
- **A-2 Rollenkatalog als Code.** `catalog/roles.yaml`: Verantwortungen aus Spec 20-rollen (Portfolio, PO, BA/RE, Reviewer, Security, DEV, QA, Release Manager, Betrieb, Auditor) mit der Abbildung auf Entra-Gruppen und auf die lokalen Rollen jeder Anwendung. Dienst-App-Rollen enthalten mindestens `events.write`, `events.read` und `events.read.all`; `events.read` ist auf freigegebene Ereignistypen beschränkt, `events.read.all` ist Tidemark/Auditor vorbehalten. Änderung nur per PR mit Genehmigung der Gruppe `security`.
- **A-3 Dienstidentitäten.** Jeder aufrufende Dienst (und jede Pipeline-Art) ist eine eigene App-Registrierung mit minimalen App-Rollen nach dem Katalog in 03. Tokens leben höchstens 60 Minuten. Empfänger prüfen Signatur, Ablauf, Audience und App-Rolle; die App-ID steht im Audit (WS-04 A-3, A-4).
- **A-4 Bibliothek Java.** `de.sdlc:sdlc-security` (Spring-Boot-4.1-Autokonfiguration): Resource Server für Entra und Mock-IdP, `@RequiresAppRole("events.write")`, Gruppen-zu-Rollen-Abbildung aus `roles.yaml`, Client-Credentials-Client mit Token-Cache und einmaliger Wiederholung bei 401, Fail-fast für lokales Login, Audit-Hilfe „Dienst oder Person“ (WS-04 A-8).
- **A-5 Bibliothek Python.** `sdlc_auth`: Token holen (Client Credentials, CI-Föderation), Token prüfen (FastAPI-Abhängigkeit `require_app_role`), Cache. Genutzt von Prüfstand, Foundry, Crucible, Aegis, Slipway, Sentinel, Tidemark, Keystone.
- **A-6 CI-Föderation.** GitHub Actions (und GitLab CI) tauschen ihr OIDC-Token gegen ein Entra-Token über föderierte Anmeldeinformationen; erlaubt nur für festgelegte `repository` + `ref`/`environment` + `workflow_ref` (z. B. nur der Foundry-Bau-Workflow auf `main` erhält `build.publish`). `id-token: write` nur in den Jobs, die es brauchen (Foundry `lint-ci` prüft das).
- **A-7 Übergang.** Statische Tokens bleiben je Endpunkt abschaltbar (`SDLC_LEGACY_SERVICE_TOKEN_ENABLED`, Standard `false` ab der Version, die A-3 umsetzt). Beide Wege parallel höchstens einen Release-Zyklus (WS-04 A-6). Bis dahin: ein eigenes statisches Token je Absender statt eines geteilten (Übersicht 7.2).
- **A-8 Mock-IdP.** Compose-Dienst `mock-oauth2-server` mit vorkonfigurierten Benutzern (je Rolle einer, synthetisch) und Dienst-Clients mit denselben Claims wie in Entra; Golden Path und Crucible-E2E nutzen ihn (WS-04 A-7).
- **A-9 Geheimnisse.** Konvention: Geheimnisse nur in GitHub Environments bzw. im Secret-Speicher der Zielplattform (Docker Secrets als Dateien unter `/run/secrets`, wie beim Alertmanager belegt); Namen nach Schema `<DIENST>_<ZWECK>`; Inventar `catalog/secrets.yaml` (Name, Besitzer, Ablage, Rotationsintervall, letzte Rotation, nie Werte). `portcullis secrets check` meldet überfällige Rotationen.
- **A-10 Rotation und Widerruf.** Rotationsintervall Standard 90 Tage für verbleibende statische Geheimnisse; Rotationsaufgaben aus Aegis (geleakte Geheimnisse) werden innerhalb von 24 Stunden umgesetzt. Widerruf eines Dienstes = Deaktivieren seiner App-Registrierung; andere Dienste sind nicht betroffen.
- **A-11 Rezertifizierung.** Vierteljährlich erzeugt `portcullis review` je Anwendung die Liste der Gruppenmitglieder und Dienst-Rollen für die Verantwortlichen. Nicht bestätigte Mitgliedschaften werden nach 14 Tagen entfernt. Ergebnis: Protokoll im Repo und `access.review_completed`.
- **A-12 Agenten.** KI-Agenten (ACTOR, company-brain) handeln mit eigener Dienstidentität und, wenn im Auftrag einer Person, mit Token-Exchange (RFC 8693, `act`-Claim). Agenten erhalten nie menschliche Freigaberollen (Spec 20-rollen).

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine Person ist in SpecLab angemeldet (WS-04 AK-1)
- **Wenn** sie Phoenix, ACTOR oder company-brain öffnet
- **Dann** ist sie ohne erneute Passworteingabe angemeldet und hat die Rollen aus ihren Gruppen

### AK-2
- **Gegeben** ein Dienst-Token ohne App-Rolle `events.write`
- **Wenn** damit `POST /api/v1/events` bei company-mcp aufgerufen wird
- **Dann** antwortet company-mcp mit 403, und das Audit nennt die App-ID
- **Kritisch** ja

### AK-3
- **Gegeben** ein abgelaufenes Dienst-Token (WS-04 AK-3)
- **Wenn** eine Übergabe gesendet wird
- **Dann** antwortet der Empfänger mit 401, der Absender holt ein neues Token und wiederholt genau einmal

### AK-4
- **Gegeben** eine Produktionskonfiguration mit `SDLC_LOCAL_LOGIN=true` (WS-04 AK-4)
- **Wenn** der Dienst startet
- **Dann** bricht der Start mit klarer Fehlermeldung ab
- **Kritisch** ja

### AK-5
- **Gegeben** ein Workflow auf einem Feature-Branch versucht, über Föderation ein Token mit `build.publish` zu holen
- **Wenn** der Tausch angefragt wird
- **Dann** lehnt Entra ab, weil `ref` nicht `main` ist

### AK-6
- **Gegeben** die App-Registrierung von Slipway wird deaktiviert
- **Wenn** Slipway und Crucible Ereignisse senden
- **Dann** wird nur Slipway abgelehnt

### AK-7
- **Gegeben** eine nicht bestätigte Gruppenmitgliedschaft in der Rezertifizierung
- **Wenn** 14 Tage vergehen
- **Dann** ist die Mitgliedschaft entfernt und im Protokoll vermerkt
