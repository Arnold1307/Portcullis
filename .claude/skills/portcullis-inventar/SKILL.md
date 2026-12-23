---
name: portcullis-inventar
description: "Geheimnis-Inventar und Rollenkatalog pflegen – neues Geheimnis eintragen, Rotation nachtragen, Rolle oder Gruppe ändern, Zugriffe bestätigen."
---

# Inventar und Rollen

Im Katalog stehen **Namen, nie Werte**.

## Geheimnis (`catalog/secrets.yaml`)
1. `portcullis scan <repos…> --inventory catalog/secrets.yaml` zeigt Fehlendes und Verwaistes.
2. Eintragen: Name, zuständige Person oder Gruppe, Ablageort, Rotationsintervall. `last_rotated` nur mit einem Datum, das der Mensch bestätigt hat.
3. Taucht ein echter Wert auf: nicht wiederholen, nicht committen, Fundort nennen und Rotation empfehlen.

## Rolle (`catalog/roles.yaml`)
- Form `bereich.recht`; jede Rolle hat einen Empfänger, ungenutzte Rollen werden gemeldet.
- Agenten erhalten keine Freigabeverantwortung (`APPROVAL` in `src/portcullis/catalog.py`).

Fertig, wenn `portcullis check` ohne neuen Befund endet.
