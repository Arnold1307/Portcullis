# Agent instructions

Read [the engineering guide](docs/engineering-guide.md), especially the role catalogue, before changing Portcullis.

- Code lives in `src/portcullis/`, tests in `tests/`. The specs describe a wider target; the README section "Grenzen" lists what is missing. Keep it truthful.
- Keep actor/resource/action, role semantics, requirements, interfaces, and architecture consistent.
- Never add credentials, tokens, private keys, or invented test accounts.
- Mark design assumptions and unresolved authorization decisions explicitly.
- Run `pytest`, `python demo/run_demo.py` and `git diff --check`; validate Markdown links.

See the [Portcullis spec-change skill](.agents/skills/portcullis-spec-change/SKILL.md) and [read-only reviewer](.agents/agents/portcullis-spec-reviewer.md).
