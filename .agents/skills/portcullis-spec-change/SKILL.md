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
5. Check links and run `git diff --check`. This spec repository has no executable login or auth tests.

