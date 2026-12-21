# Goalpost Guard

Goalpost Guard is a Claude plugin for keeping software-engineering claims tied to evidence.

## What it does

The plugin ships instruction-only skills that help Claude:

- protect tests from being weakened merely to make a suite green;
- distinguish a real test failure from a test that is genuinely incorrect;
- require a relevant test run after implementation changes before claiming that tests pass;
- separate recorded evidence from conversational confidence;
- report what was actually tested, what changed, and what remains unverified.

## Privacy

This release is instruction-only. It does not ship command hooks, local executables, MCP servers, network clients, or telemetry.

## Skills

- `skills/goalpost-guard/` — general evidence-first completion and verification guidance.
- `skills/test-integrity/` — guidance for evaluating and fixing test changes.
- `skills/evidence/` — guidance for reporting concrete evidence.

## Directory validation

Validate the plugin in the Claude developer portal before submission. The portal performs additional validation and security checks.
