# AGENTS.md — wellmanifest/session-recovery

This repository is `HOME wellmanifest`, `SHAPE domain_pack`. It owns the normative standard for LLM host session resilience, crash isolation, automated storage salvage, and workspace state rehydration.

## Core Rules

1. **Memory is an advisory cache**: Conversation history is never durable task storage. Truth belongs to Git commits, active ticket `intent.json`, execution leases, and cryptographic verification receipts.
2. **Crash isolation**: One corrupted session must never prevent access to other sessions or cause host TUI/CLI panics.
3. **Automated salvage**: Storage corruption triggers automatic quarantine and salvage.
4. Conformance is verified via `python3 standard/conformance.py` and `tests/test_conformance.py`.
