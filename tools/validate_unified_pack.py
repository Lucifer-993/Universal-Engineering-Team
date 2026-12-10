#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path


def fail(errors, message):
    errors.append(message)


def validate(root):
    errors = []
    required = [
        root / ".github" / "copilot-instructions.md",
        root / "README.md",
        root / "INSTALL.md",
        root / "OPENCODE.md",
        root / "LICENSE",
        root / "CONTRIBUTING.md",
        root / "SECURITY.md",
        root / "docs" / "INTEGRATION_AUDIT.md",
        root / "docs" / "MASTER_ENGINEERING_BLUEPRINT.md",
        root / "docs" / "FILE_INVENTORY.json",
    ]
    for path in required:
        if not path.is_file():
            fail(errors, f"Missing required file: {path.relative_to(root)}")

    agent_files = sorted((root / ".github" / "agents").glob("*.agent.md"))
    if len(agent_files) < 18:
        fail(errors, f"Expected at least 18 custom agents; found {len(agent_files)}")
    for path in agent_files:
        text = path.read_text(encoding="utf-8")
        if "description:" not in text[:200]:
            fail(errors, f"Agent lacks description frontmatter: {path.relative_to(root)}")

    prompt_files = sorted((root / ".github" / "prompts").glob("*.prompt.md"))
    if len(prompt_files) < 10:
        fail(errors, f"Expected at least 10 prompt files; found {len(prompt_files)}")
    for path in prompt_files:
        text = path.read_text(encoding="utf-8")
        if "description:" not in text[:200]:
            fail(errors, f"Prompt lacks description frontmatter: {path.relative_to(root)}")

    skill_dirs = sorted((root / ".github" / "skills").iterdir()) if (root / ".github" / "skills").is_dir() else []
    skills = []
    for directory in skill_dirs:
        if directory.is_dir():
            skill = directory / "SKILL.md"
            if not skill.is_file():
                fail(errors, f"Skill directory lacks SKILL.md: {directory.relative_to(root)}")
                continue
            text = skill.read_text(encoding="utf-8")
            if not re.search(r"^name:\s*\S+", text[:300], re.MULTILINE):
                fail(errors, f"Skill lacks name metadata: {directory.relative_to(root)}")
            if not re.search(r"^description:\s*.+", text[:300], re.MULTILINE):
                fail(errors, f"Skill lacks description metadata: {directory.relative_to(root)}")
            skills.append(directory.name)
    if len(skills) < 30:
        fail(errors, f"Expected at least 30 skills; found {len(skills)}")

    workflows = sorted((root / "workflows").glob("*.md"))
    if len(workflows) < 18:
        fail(errors, f"Expected at least 18 workflows; found {len(workflows)}")

    for path in root.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".md", ".json", ".txt"}:
            text = path.read_text(encoding="utf-8", errors="replace")
            for match in re.finditer(r"\[[^\]]+\]\(([^)#]+)", text):
                target = match.group(1).strip("<>")
                if "://" in target:
                    continue
                resolved = (path.parent / target).resolve()
                if not resolved.exists():
                    fail(errors, f"Broken relative link in {path.relative_to(root)}: {target}")
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    errors = validate(root)
    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALIDATION OK")
    print("Custom agents:", len(list((root / ".github" / "agents").glob("*.agent.md"))))
    print("Skills:", len([p for p in (root / ".github" / "skills").iterdir() if p.is_dir()]))
    print("Prompts:", len(list((root / ".github" / "prompts").glob("*.prompt.md"))))
    print("Workflows:", len(list((root / "workflows").glob("*.md"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
