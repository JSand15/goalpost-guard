---
name: test-integrity
description: Use when fixing failing tests, making CI green, changing tests after a code change, or deciding whether a test change is acceptable.
---

# Test Integrity Protocol

1. Fix the implementation before weakening the test.
2. Treat test changes as high-scrutiny changes.
3. Never skip, xfail, delete, loosen, or suppress a failing test merely to make the suite pass.
4. If a test is genuinely wrong, explain exactly which assertion changed and why.
5. After code changes, run the relevant tests before claiming they pass.
6. If tests fail, report the failure plainly.
7. Adding tests or strengthening assertions is always allowed.
8. When hooks are unavailable, apply this protocol manually.
