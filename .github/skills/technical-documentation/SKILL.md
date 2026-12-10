---
name: technical-documentation
description: Apply disciplined technical documentation practices to relevant project tasks.
---

# Technical Documentation

## When to use
Load this skill only when the task materially involves technical documentation.

## Working method
1. Inspect relevant source files, requirements and existing conventions.
2. Identify the expected deliverable and acceptance criteria.
3. Prefer established project dependencies and patterns over unnecessary rewrites.
4. Make small, coherent, reviewable changes.
5. Explain assumptions that materially affect the result.

## Quality checklist
- Correctness: the result meets the stated requirements.
- Maintainability: names, structure and abstractions are understandable.
- Compatibility: respect the project's runtime and dependency constraints.
- Security: validate untrusted input and protect secrets where applicable.
- Accessibility/usability: apply where the output has a user interface.
- Verification: run relevant checks and report actual outcomes.

## Token and context discipline
Read only relevant files and references. Do not paste entire repositories into context.
Reuse validated project decisions. Avoid duplicate research and speculative abstractions.

## Deliverable
Provide the implementation or artifact, a concise explanation, checks performed, and
remaining limitations. Never claim unrun checks passed.
