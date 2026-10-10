# Changelog

All notable changes to `wellmanifest/session-recovery` will be documented in this file.

## [0.1.0] - 2026-10-10

### Added
- Initial specification of LLM Host Session Recovery Standard.
- Normative Policy (`standard/POLICY.md`) with S0-S5 conformance levels.
- JSON Schema `wellmanifest.session-recovery/v1` (`standard/session-recovery.schema.json`).
- Deterministic conformance script (`standard/conformance.py`) with `check`, `salvage`, and `rehydrate` commands.
- Test suite verifying healthy SQLite checks, corrupted database salvage, and rehydration envelope generation (`tests/test_conformance.py`).
