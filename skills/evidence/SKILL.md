---
name: evidence
description: Show what Claude actually ran and changed this session as a concise evidence table. Use when the user says /evidence, asks what was run, asks whether tests were run, asks for proof, or is preparing a pull request.
---

# Evidence

Run the bundled evidence script and present its output.

Rules:
- Report recorded commands, edited files, and pass/fail status.
- Distinguish ledger evidence from conversation statements.
- If the ledger is missing, say so and do not invent entries.
- Never claim a test passed unless the ledger records a successful test command.
