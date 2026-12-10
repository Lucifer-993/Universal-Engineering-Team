---
description: Recode a measured Python bottleneck or component in Rust incrementally.
---

# Python-to-Rust Migration

1. Baseline behavior and performance.
2. Define parity fixtures and public interface.
3. Choose one bounded migration target.
4. Implement the Rust module behind an explicit fallback.
5. Run parity tests, benchmarks and packaging checks.
6. Retain rollback and do not claim parity without evidence.

