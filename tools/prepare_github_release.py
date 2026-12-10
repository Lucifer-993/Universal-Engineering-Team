#!/usr/bin/env python3
"""Prepare and, only with explicit confirmation, publish a project to GitHub."""

import argparse
import json
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path


SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build", ".pytest_cache"}
SECRET_PATTERNS = [
    re.compile(r"(?i)(?:api[_-]?key|client[_-]?secret|password|access[_-]?token)\s*[:=]\s*[\"'][^\"']{8,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})"),
]


def which(name):
    found = shutil.which(name)
    if found:
        return found
    candidates = []
    if name == "git":
        candidates = [
            r"C:\Program Files\Git\cmd\git.exe",
            r"C:\Program Files\Git\bin\git.exe",
        ]
    elif name == "gh":
        candidates = [r"C:\Program Files\GitHub CLI\gh.exe"]
    for candidate in candidates:
        if Path(candidate).is_file():
            return candidate
    return None


def run(command, cwd=None, capture=True):
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.STDOUT if capture else None,
    )
    return result.returncode, (result.stdout or "").strip()


def source_files(root):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def readiness(root):
    root = root.resolve()
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": str(root),
        "missing": [],
        "warnings": [],
        "secret_findings": [],
        "git": {},
    }

    standard = {
        "README.md": "README or documentation entry point",
        "LICENSE": "License",
        ".gitignore": "Source-control exclusions",
        "CONTRIBUTING.md": "Contribution guide",
        "SECURITY.md": "Security policy",
        ".github": "GitHub configuration directory",
    }
    for name, purpose in standard.items():
        if not (root / name).exists():
            report["missing"].append({"path": name, "purpose": purpose})

    sensitive_names = re.compile(r"(?i)(^|\.)(?:\.env|credentials?|secrets?|.*\.pem|.*\.key)$")
    text_suffixes = {
        ".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".ini", ".cfg",
        ".py", ".js", ".ts", ".php", ".sql", ".ps1", ".sh", ".env",
    }
    for path in source_files(root):
        rel = path.relative_to(root).as_posix()
        if sensitive_names.search(path.name):
            report["secret_findings"].append({
                "path": rel,
                "reason": "Sensitive-looking filename",
            })
        if path.suffix.lower() in text_suffixes:
            text = path.read_text(encoding="utf-8", errors="replace")
            for pattern in SECRET_PATTERNS:
                if pattern.search(text):
                    report["secret_findings"].append({
                        "path": rel,
                        "reason": "Potential secret or private key",
                    })
                    break

    git = which("git")
    gh = which("gh")
    report["tools"] = {"git": git, "gh": gh}
    if git:
        code, output = run([git, "status", "--short", "--branch"], cwd=root)
        report["git"]["status"] = output if code == 0 else "unavailable"
        code, output = run([git, "remote", "-v"], cwd=root)
        report["git"]["remotes"] = output if code == 0 else ""
        code, output = run([git, "rev-parse", "--is-inside-work-tree"], cwd=root)
        report["git"]["initialized"] = code == 0 and output.strip() == "true"
    else:
        report["warnings"].append("Git executable is unavailable.")
    if not gh:
        report["warnings"].append("GitHub CLI is unavailable.")
    elif git:
        code, output = run([gh, "auth", "status"], cwd=root)
        report["github_auth"] = "authenticated" if code == 0 else "not-authenticated"

    return report


def build_archive(project, archive_name):
    archive = project / archive_name
    if archive.exists():
        archive.unlink()
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as package:
        for path in source_files(project):
            if path == archive:
                continue
            package.write(path, path.relative_to(project).as_posix())
    return archive


def publish(project, repo, visibility, tag, archive_name):
    git = which("git")
    gh = which("gh")
    if not git or not gh:
        raise RuntimeError("Git and GitHub CLI are required.")

    code, _ = run([gh, "auth", "status"], cwd=project)
    if code != 0:
        raise RuntimeError("GitHub CLI is not authenticated.")

    code, inside = run([git, "rev-parse", "--is-inside-work-tree"], cwd=project)
    if code != 0:
        run([git, "init", "-b", "main"], cwd=project)

    code, remote = run([git, "remote", "get-url", "origin"], cwd=project)
    if code != 0:
        code, _ = run([gh, "repo", "view", repo, "--json", "name"], cwd=project)
        if code == 0:
            code, output = run(
                [git, "remote", "add", "origin", f"https://github.com/{repo}.git"],
                cwd=project,
            )
            if code != 0:
                raise RuntimeError(output)
        else:
            visibility_flag = "--public" if visibility == "public" else "--private"
            code, output = run(
                [gh, "repo", "create", repo, visibility_flag, "--source", str(project), "--remote", "origin"],
                cwd=project,
                capture=False,
            )
            if code != 0:
                raise RuntimeError("GitHub repository creation failed.")

    run([git, "add", "-A"], cwd=project)
    code, staged = run([git, "diff", "--cached", "--quiet"], cwd=project)
    if code != 0:
        code, output = run([git, "commit", "-m", f"Prepare GitHub release {tag}"], cwd=project)
        if code != 0:
            raise RuntimeError(output)

    code, branch = run([git, "branch", "--show-current"], cwd=project)
    if code != 0 or not branch:
        run([git, "branch", "-M", "main"], cwd=project)
    run([git, "push", "-u", "origin", "HEAD"], cwd=project, capture=False)

    code, tags = run([git, "tag", "--list", tag], cwd=project)
    if not tags:
        code, output = run([git, "tag", "-a", tag, "-m", f"Release {tag}"], cwd=project)
        if code != 0:
            raise RuntimeError(output)
    run([git, "push", "origin", tag], cwd=project, capture=False)

    archive = build_archive(project, f"{project.name}-{tag}.zip")
    code, output = run(
        [gh, "release", "create", tag, str(archive), "--generate-notes", "--title", f"{project.name} {tag}"],
        cwd=project,
        capture=False,
    )
    if code != 0:
        raise RuntimeError(f"Release creation failed: {output}")
    return archive


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--repo")
    parser.add_argument("--tag", default="v1.0.0")
    parser.add_argument("--visibility", choices=("public", "private"), default="public")
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--confirm-publish")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    if not project.is_dir():
        print(f"ERROR: project directory missing: {project}", file=sys.stderr)
        return 2

    report = readiness(project)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(f"GitHub readiness: {project}")
        print(f"Missing standard files: {len(report['missing'])}")
        for item in report["missing"]:
            print(f"- {item['path']}: {item['purpose']}")
        print(f"Secret/private-data findings: {len(report['secret_findings'])}")
        for item in report["secret_findings"]:
            print(f"- {item['path']}: {item['reason']}")
        print("Git:", report["git"].get("status", "unavailable"))
        print("GitHub auth:", report.get("github_auth", "unavailable"))

    if not args.publish:
        return 1 if report["secret_findings"] else 0

    expected = f"{args.repo}@{args.visibility}@{args.tag}" if args.repo else ""
    if args.confirm_publish != expected:
        print(
            "ERROR: add --confirm-publish OWNER/REPO@public|private@TAG "
            "after explicit publication approval.",
            file=sys.stderr,
        )
        return 3
    if report["secret_findings"]:
        print("ERROR: secret/private-data findings block publication.", file=sys.stderr)
        return 4
    try:
        archive = publish(project, args.repo, args.visibility, args.tag, f"{project.name}-{args.tag}.zip")
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 5
    print(f"Published release archive: {archive}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
