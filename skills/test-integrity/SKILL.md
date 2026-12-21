---
name: test-integrity
description: Use when evaluating a failing test or deciding whether a test change is justified.
---

# Test Integrity

Fix the implementation before weakening a test.

- Do not delete, skip, loosen, or suppress a failing test merely to make results look successful.
- If a test is genuinely incorrect, explain the exact assertion and why it is incorrect.
- After implementation changes, verify the relevant tests before stating that they pass.
- Treat recorded test output as stronger evidence than conversational confidence.
- If evidence is missing, say that it is missing.
