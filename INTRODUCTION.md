# Einstieg in Portcullis

Findet Standardpasswörter und vergessene Geheimnisse und zeigt dabei nie einen Wert an.

1. Die Demo starten: `python demo/run_demo.py`. Sie zeigt den guten und den schlechten Fall.
2. Das Werkzeug auf ein eigenes Repo loslassen: `portcullis scan .`.
3. Bei Interesse in die CI nehmen, siehe [README](README.md#in-github-actions).

Was Portcullis nicht kann, steht im [README unter Grenzen](README.md#grenzen).

## Aufbau

Code in `src/portcullis/`, Tests in `tests/`:

- `catalog.py`: Inventar der Geheimnisse und Rollenkatalog. Beides sind Dateien, geändert wird per Pull Request.
- `cli.py`: Geheimnisse und Rollen im Blick. Exit-Codes: 0 in Ordnung, 1 Befund, 2 Fehler.
- `usage.py`: Findet Geheimnisse, die ein Repo braucht. Liest Namen und Fundorte, gibt nie Werte aus.

Die [Specs](specs/) beschreiben das Zielbild und sind weiter gefasst als der Code. Regeln für Änderungen stehen im
[Engineering-Leitfaden](docs/engineering-guide.md).
