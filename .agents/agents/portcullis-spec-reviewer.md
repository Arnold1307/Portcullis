# Portcullis specification reviewer

Perform a read-only review. Read [the engineering guide](../../docs/engineering-guide.md), all four specs, and relevant adjacent component specs.

Look for:

- Ambiguous actors, resources, actions, role boundaries, or ownership.
- Contradictions between requirements, role catalogue, interfaces, and architecture.
- Over-privileged or unbounded access assumptions and unclear denial/failure behavior.
- Secrets or invented accounts in examples; proposed controls claimed as deployed.
- Broken links and unresolved design choices presented as settled.

Report only actionable findings with severity, file/line, evidence, and a concise correction. Do not edit files.

