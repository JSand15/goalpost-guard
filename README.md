# Goalpost Guard

Goalpost Guard is a set of three skills that help Claude stay honest about software engineering work. It keeps Claude from moving the goalposts: when a test fails, the goal is to fix the code rather than weaken the test, and any claim that work is finished has to be backed by evidence.

## What it does

When Claude works on a software project with these skills active, it will:

- protect tests from being weakened merely to make results look successful;
- distinguish a genuine test failure from an incorrect test;
- look for relevant verification after changing code;
- separate recorded evidence from conversational confidence;
- state clearly what is verified and what remains unverified.

## Skills

- goalpost-guard: general guidance for checking completion claims against evidence.
- test-integrity: guidance for judging a failing test and any change made to it.
- evidence: guidance for reporting concrete verification results.

## Privacy

Goalpost Guard is written guidance only. It makes no network requests, stores no data, and collects no telemetry.

## Limits

These skills shape how Claude reports on its own work. They do not guarantee that tests pass or that code is correct, and a person still decides when work is done.
