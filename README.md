# Goalpost Guard

Goalpost Guard is a local Claude Code plugin for keeping engineering claims tied to observable evidence.

## Safety and privacy

- No network calls.
- Hook failures fail open so the plugin cannot strand a session.
- Local session ledgers contain limited command metadata and paths, with redaction and truncation.
- Project ledgers are gitignored.
- The plugin does not intentionally transmit project data to an external service.

## Current release

Version 0.1.0 is the initial foundation. It vendors integrity-core under core/ic_core and provides evidence-oriented guidance plus local hook telemetry.

## Directory readiness

Run `claude plugin validate .` before submission. The Claude directory portal performs additional validation and a security scan.
