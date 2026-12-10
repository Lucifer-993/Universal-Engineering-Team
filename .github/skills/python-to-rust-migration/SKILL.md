---
name: python-to-rust-migration
description: Perform incremental evidence-based migration of Python modules or hot paths to Rust.
---

# Python-to-Rust Migration

## Activation
Use only when profiling shows a Rust migration is justified or a deployment target requires native code.

## Method
1. Capture Python behavior, public interfaces, data formats and representative fixtures.
2. Define parity, error handling and benchmark acceptance criteria.
3. Select one bounded module or function; do not perform a repository-wide rewrite.
4. Implement behind a selectable fallback or adapter.
5. Add interoperability, serialization and resource-cleanup tests.
6. Run parity tests and repeat benchmarks in the target environment.
7. Prepare rollback and migration documentation.

## Safety
Stop for scope ambiguity affecting persistence or public APIs. Do not present migration as complete without parity,
benchmark and packaging evidence.

