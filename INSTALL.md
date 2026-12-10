# Installation

## Repository installation
1. Back up existing `.github/copilot-instructions.md`, `.github/agents/`, `.github/skills/` and `.github/prompts/`.
2. Copy those four directories from this package into the target repository.
3. Open the repository in VS Code and reload Copilot/customization discovery.
4. Run `python tools/validate_unified_pack.py --root .`.

The package uses standard Markdown customizations. It does not install dependencies or modify provider/model settings.

## Optional audit tools
Run static project auditing without installing dependencies:

```powershell
python tools/audit_project.py C:\path\to\project --format text --fail-on high
```

Preview a Python portable/EXE build without building:

```powershell
python tools/build_python_app.py --project C:\path\to\project --entry main.py
```

Browser automation requires an independently reviewed and pinned Playwright installation.

## Uninstall
Remove only the files copied during installation or restore the repository backup. Original source archives remain
in `archive/original-package-backups/`.

