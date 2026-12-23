---
name: portcullis-spec-change
description: Use when editing Portcullis identity, role, access, secret-handling, interface, or architecture specifications.
---

# Portcullis spec change

Read [the engineering guide](../../../docs/engineering-guide.md), all files in [`specs/`](../../../specs/), and relevant neighboring project specs.

## Checklist

1. Define the actor, resource, action, and boundary affected by the proposed change.
2. Preserve requirement identifiers and update the role catalogue, interfaces, and architecture consistently.
3. Specify least privilege, lifecycle, and failure/denial behavior where the source requirements call for it.
4. Do not include real credentials or claim deployed authentication controls. Label unresolved decisions.
5. Compare each claim with `src/` and the README section "Grenzen": the specs describe more than the code does. Run `pytest`, `python demo/run_demo.py` and `git diff --check`, and check Markdown links.

