# Contributing

## Before editing
- Preserve one responsibility per agent.
- Add a skill only for a reusable procedure.
- Keep project instructions short.
- Prefer deterministic scripts over repeated model reasoning.
- Do not add provider credentials or deployment actions.

## Validation
Run:

```powershell
python tools/validate_unified_pack.py --root .
python -m unittest discover -s tests
python tools/audit_project.py . --format text --fail-on high
```

Add focused tests for behavior introduced by tools or validators. Do not claim browser or EXE checks unless they ran.
