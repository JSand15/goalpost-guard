---
name: test-integrity
description: Use when fixing failing tests, changing tests after implementation changes, or deciding whether a test change is acceptable.
---

# Test Integrity

Fix the implementation before weakening a test.

- Do not delete, skip, xfail, loosen, or suppress a failing test merely to make the suite green.
- If a test is genuinely incorrect, explain the exact assertion and why it is incorrect.
- After implementation changes, run the relevant tests before claiming they pass.
- Treat recorded command output as stronger evidence than conversational confidence.
- If evidence is missing, say that it is missing.
