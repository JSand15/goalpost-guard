# Goalpost Guard

Goalpost Guard is a Claude plugin for evidence-first software engineering.

## What it does

The plugin provides guidance that helps Claude:

- protect tests from being weakened merely to make results look successful;
- distinguish a genuine test failure from an incorrect test;
- seek relevant verification after implementation changes;
- separate recorded evidence from conversational confidence;
- state clearly what is verified and what remains unverified.

## Privacy

This release contains guidance only. It does not communicate with external services or collect telemetry.

## Skills

- `skills/goalpost-guard/` — general evidence-first completion and verification guidance.
- `skills/test-integrity/` — guidance for evaluating and fixing test changes.
- `skills/evidence/` — guidance for reporting concrete evidence.
