# Integration Audit

## Package 1: OPENCODE X 1.0.0
Strengths:
- 56 agents, 80 skills, 12 workflows and a deterministic registry/planner.
- Broad multi-domain coverage and evaluation scaffolding.
- Local-first model routing and safe additive adapter concepts.
- Strong reusable starter framework and package validation.

Limitations:
- No claim of every specialist being production-benchmarked.
- Some agent and skill coverage overlaps.
- OpenCode-specific metadata and schema assumptions require adaptation for VS Code/Copilot.
- Model defaults are placeholders and must be configured against installed providers.

## Package 2: OPENCODE NEXUS 0.1.0
Strengths:
- Lean routing and token-discipline rules.
- Explicit project memory, acceptance matrix and merge contract.
- Strong security, Rust readiness, web, Python desktop and writing procedures.
- Conservative dry-run installer and deterministic doctor validation.

Limitations:
- Smaller catalog and independent namespace.
- 13 agents and 24 skills do not cover every engineering domain.
- Original installer targets an OpenCode directory layout.
- No built-in VS Code agent/skill/prompt integration.

## Complete inventory
The source discovery found 272 source files: 209 Markdown, 36 JSON, 14 Python, 9 Python cache, 1 PowerShell,
1 shell script, 1 TOML and 1 extensionless file. A machine-readable inventory is in
[FILE_INVENTORY.json](FILE_INVENTORY.json). Original ZIP backups are included in the final package.

## Duplicates and overlaps
- Multiple orchestrator and router concepts: merged into one chief orchestrator.
- Web, Python, architecture, security, testing and documentation overlap: merged by ownership and retained only
  one primary procedure per capability.
- Codebase exploration/debugging/test/refactoring skills: retained the stronger engineering procedures.
- NEXUS web/Python/Rust/release procedures: retained as specialized NEXUS-derived skills.
- Creative-writing agents: retained as a cataloged future extension rather than loading them by default.

## Conflicting instructions
- OPENCODE X allows resource ranking and OpenCode adapter output; NEXUS insists on a 1–3 skill minimum set.
- Resolved by defaulting to the NEXUS minimum-loading rule and deterministic narrow validation.
- OPENCODE X’s model routing is policy-based, while NEXUS does not require a model tier.
- Resolved by avoiding provider/model claims and making model selection optional.

## Missing capabilities
- The original packs do not prove all agent behavior end to end.
- Repository memory, RAG, MCP and background execution require per-project configuration and are not claimed.
- VS Code/Copilot capabilities must be verified against the installed editor version.

## Compatibility and recommendations
- Use `.github/copilot-instructions.md`, `.github/agents/*.agent.md`, `.github/skills/*/SKILL.md` and
  `.github/prompts/*.prompt.md` for repository-local customization.
- Keep provider/model settings outside prompts.
- Keep project-specific memory under project-controlled documentation.
- Preserve original packages until validation and release approval.

