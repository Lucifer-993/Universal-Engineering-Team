# Universal AI Engineering Team

> Repository name: **Universal-Engineering-Team**
> GitHub title: **Universal Engineering Team — VS Code and OpenCode Engineering Skill Pack**

A unified, reusable VS Code and GitHub Copilot customization package built from two independent source packs.

## Included
- A chief engineering orchestrator and 9 specialist agent roles.
- A consolidated, selective skill library.
- Reusable prompts for transformation, debugging, security and review.
- Master workflows, templates and installation guidance.
- Deterministic validation tooling.
- Original package archives preserved as provenance backups.

## Primary specialization
- HTML5/CSS3/JavaScript frontend and browser verification
- PHP backend security and PDO/SQL integration
- SQL schemas, migrations and query review
- Python application, GUI, automation and portable packaging
- Incremental, evidence-gated Python-to-Rust migration
- Deterministic local project auditing
- Portable EXE build preview and verification workflow
- End-to-end browser test template
- GitHub deployment readiness and release workflow

"25x" is not treated as an untested benchmark. The intended increase comes from deeper stack procedures,
dedicated specialist roles, targeted workflows and measurable verification gates.

## Install
For a repository, copy `.github/copilot-instructions.md`, `.github/agents/`, `.github/skills/` and `.github/prompts/`
into the repository root. Repository instructions apply to that project. Personal reusable skills may be installed
separately through the VS Code-supported location for user skills; avoid duplicating project rules globally.

See [INSTALL.md](INSTALL.md) for confirmed steps and safeguards.

## OpenCode
OpenCode can consume the same workflows as project-local Markdown resources. Preview installation:

```powershell
python tools/install_opencode.py --target C:\path\to\project
```

Apply the resources and optionally create project instructions:

```powershell
python tools/install_opencode.py --target C:\path\to\project --apply --write-agents-md
```

See [OPENCODE.md](OPENCODE.md) for routing and model-configuration notes.

## Publish another project to GitHub

Preview a repository/release plan without changing or publishing anything:

```powershell
python tools/prepare_github_release.py --project C:\path\to\project --repo owner/repository --tag v1.0.0
```

Run only after review and explicit approval:

```powershell
python tools/prepare_github_release.py --project C:\path\to\project --repo owner/repository --tag v1.0.0 --visibility public --publish --confirm-publish owner/repository@public@v1.0.0
```

The publisher refuses publication when it finds potential secrets/private-key material.


---

## 💖 Support the Developer & Keep It Free

If this toolbox saved your billable hours and improved your workflow, consider supporting development and future maintenance:

* **Developer:** Ashapura Digitals ([https://bhashya.in/ad](https://bhashya.in/ad))
* **Support the project:** [Buy me a Chai](https://sultansingh.in/support/)
* **Bug reports and ideas:** [Report a bug or suggest an improvement](https://sultansingh.in/report/)
