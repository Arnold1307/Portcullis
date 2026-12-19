# Agent instructions

Read [the engineering guide](docs/engineering-guide.md), especially the role catalogue, before changing Portcullis.

- This repository contains specifications, not an implemented identity service.
- Keep actor/resource/action, role semantics, requirements, interfaces, and architecture consistent.
- Never add credentials, tokens, private keys, or invented test accounts.
- Mark design assumptions and unresolved authorization decisions explicitly.
- Validate Markdown links and run `git diff --check`; do not claim runtime auth tests.

See the [Portcullis spec-change skill](.agents/skills/portcullis-spec-change/SKILL.md) and [read-only reviewer](.agents/agents/portcullis-spec-reviewer.md).

