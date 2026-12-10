---
name: python-performance
description: Profile Python before optimizing or considering Rust migration.
---

# Python Performance

## Activation
Use for slow Python startup, computation, I/O, rendering or packaging workloads.

## Method
1. Establish representative input, environment and success criteria.
2. Record baseline throughput or latency.
3. Use profiling tools or existing instrumentation to find hot paths.
4. Optimize algorithms, I/O, caching or data structures before changing language.
5. Add benchmarks or regression timing tests only where stable and meaningful.

## Rust gate
Consider Rust only for a confirmed hot path with portability/performance requirements. Preserve a Python fallback until
parity and benchmark targets pass.

