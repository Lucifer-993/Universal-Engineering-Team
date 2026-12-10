---
name: exe-portable-packaging
description: Prepare and verify portable Python or native application releases.
---

# EXE and Portable Packaging

## Activation
Use for standalone EXE, ZIP-portable application or Windows installer work.

## Method
Define entry point and supported architecture. Inventory dependencies/assets. Separate read-only binaries from writable
data. Review native libraries and signing. Test clean profile, first run, core workflows, upgrade and rollback.

## Safety
A packaging preview must not install dependencies or execute generated build output unless explicitly approved.
