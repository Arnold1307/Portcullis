# Agent instructions

Read [the engineering guide](docs/engineering-guide.md), especially the role catalogue, before changing Portcullis.

- Code lives in `src/portcullis/`, tests in `tests/`. The specs describe a wider target; the README section "Grenzen" lists what is missing. Keep it truthful.
- Keep actor/resource/action, role semantics, requirements, interfaces, and architecture consistent.
- Never add credentials, tokens, private keys, or invented test accounts.
- Mark design assumptions and unresolved authorization decisions explicitly.
- Run `pytest`, `python demo/run_demo.py` and `git diff --check`; validate Markdown links.

See the [Portcullis spec-change skill](.agents/skills/portcullis-spec-change/SKILL.md) and [read-only reviewer](.agents/agents/portcullis-spec-reviewer.md).

## Agents and skills for this code

Read the matching file before you start; Claude Code loads them by itself.

| File | Use for |
|---|---|
| [`portcullis-inventar`](.claude/skills/portcullis-inventar/SKILL.md) | Skill: Geheimnis-Inventar und Rollenkatalog pflegen |
| [`portcullis-fundmuster`](.claude/skills/portcullis-fundmuster/SKILL.md) | Skill: Erkennung von Geheimnissen in portcullis scan anpassen |
| [`portcullis-zugriff-reviewer`](.claude/agents/portcullis-zugriff-reviewer.md) | Agent: Prüft Portcullis-Änderungen auf ausgegebene Geheimniswerte, zu weite Rechte und Freigaben durch Agenten |
