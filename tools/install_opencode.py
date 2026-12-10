#!/usr/bin/env python3
"""Preview or install the package as conservative OpenCode project assets."""

import argparse
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GITHUB = ROOT / ".github"


def transformed_agent(source):
    text = source.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            frontmatter = parts[1].strip()
            body = parts[2].strip()
            if "chief-orchestrator" in source.name:
                frontmatter += "\nmode: primary"
            else:
                frontmatter += "\nmode: subagent"
            return f"---\n{frontmatter}\n---\n\n{body}\n"
    return text


def plan(target, write_agents_md=False):
    operations = []
    for source in sorted((GITHUB / "agents").glob("*.agent.md")):
        name = source.name.replace(".agent.md", ".md")
        target_file = target / ".opencode" / "agents" / f"uet-{name}"
        operations.append((source, target_file, "agent"))
    for source_dir in sorted((GITHUB / "skills").iterdir()):
        source = source_dir / "SKILL.md"
        if source.is_file():
            target_file = target / ".opencode" / "skills" / source_dir.name / "SKILL.md"
            operations.append((source, target_file, "skill"))
    if write_agents_md:
        operations.append((GITHUB / "copilot-instructions.md",
                           target / "AGENTS.md", "agents-md"))
    return operations


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--write-agents-md", action="store_true")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    operations = plan(target, args.write_agents_md)
    conflicts = [dest for _, dest, _ in operations if dest.exists()]
    print(f"Target: {target}")
    print(f"Resources planned: {len(operations)}")
    if conflicts:
        print("Existing targets (will not overwrite):")
        for dest in conflicts:
            print(f" - {dest}")
    if not args.apply:
        print("Preview only. Add --apply to install.")
        return 0

    copied = 0
    for source, dest, kind in operations:
        if dest.exists() and not args.force:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if kind == "agent":
            dest.write_text(transformed_agent(source), encoding="utf-8")
        elif kind == "agents-md":
            text = source.read_text(encoding="utf-8")
            dest.write_text("# AGENTS.md - Universal Engineering Team\n\n" + text, encoding="utf-8")
        else:
            shutil.copy2(source, dest)
        copied += 1
    print(f"Copied/created: {copied}")
    print(f"Skipped existing: {len(conflicts) if not args.force else 0}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
