---
name: portcullis-fundmuster
description: "Erkennung von Geheimnissen in portcullis scan anpassen – neue Dateiart, neues Namensmuster, riskanter Standardwert, Fehlalarm."
---

# Fundmuster

1. Beide Richtungen zuerst als Zeile in `test_what_counts_as_a_secret`: ein Fall, der zählt, und ein ähnlicher, der nicht zählt.
2. Dateiart in `_kind()`, Muster als Konstante oben in `src/portcullis/usage.py`.
3. Ausgegeben werden Name, Datei, Zeile und Art. `test_scan_never_prints_values` deckt jede neue Ausgabe mit ab.
4. Einzelne bewusste Ausnahmen über `# portcullis:allow <Grund>`; der Grund ist Pflicht. Ein häufiger Fehlalarm verlangt ein engeres Muster.

Fertig, wenn der Scan über die Nachbar-Repos vor und nach der Änderung verglichen ist und du jede Abweichung erklären kannst.
