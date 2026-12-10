---
name: portable-python-packaging
description: Package Python applications for dependable Windows or cross-platform portable use.
---

# Portable Python Packaging

## Activation
Use for PyInstaller, Nuitka, installers, standalone executables or portable Python applications.

## Method
1. Record the supported OS, architecture, Python runtime and dependency versions.
2. Pin dependencies and inventory asset, plugin and native-library requirements.
3. Separate writable user data from read-only application files.
4. Avoid machine-specific absolute paths and write a clean entry point.
5. Build in an isolated or known environment and inspect generated artifacts.
6. Test launch and core workflows from a clean profile and writable location.

## Verification
Test first launch, missing assets, updateable data, error reporting and uninstall/rollback if applicable.

