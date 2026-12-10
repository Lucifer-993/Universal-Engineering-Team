# OpenCode Usage

## Install
OpenCode resources use project-local `.opencode/agents/*.md` and `.opencode/skills/*/SKILL.md` directories.

Preview:

```powershell
python tools/install_opencode.py --target C:\path\to\project
```

Install:

```powershell
python tools/install_opencode.py --target C:\path\to\project --apply --write-agents-md
```

The installer never overwrites existing files. Use `--force` only after backing up the target.

## Configure the model
Configure the provider/model in your installed OpenCode version. Do not place API keys in this repository or in prompts.
Confirm the exact provider/model syntax against the installed OpenCode documentation because model configuration formats
can change.

## Use
Select the chief orchestrator or one specialist through your normal OpenCode project workflow. Give bounded instructions:

```text
Audit this PHP/SQL website. Find broken links and assets, global CSS conflicts,
security findings and end-to-end workflow risks. Run only local safe checks.
```

```text
Package this Python app as a portable Windows application. Preview first.
Do not install PyInstaller or build until I approve the dependencies.
```

```text
Profile the Python hot path and decide whether Rust migration is justified.
Use one bounded module and provide parity and benchmark acceptance criteria.
```

The router should load only a relevant lead agent and one to three skills. Keep provider/model permissions restrictive,
require approval for destructive operations and verify every change with available tools.
