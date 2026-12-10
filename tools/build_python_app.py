#!/usr/bin/env python3
"""Preview or run a portable Python packaging checklist and PyInstaller build."""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def command(label, argv, cwd):
    print(f"\n[{label}]")
    print(" ".join(str(arg) for arg in argv))
    result = subprocess.run(argv, cwd=cwd)
    if result.returncode:
        raise SystemExit(result.returncode)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--entry", required=True)
    parser.add_argument("--name", default="portable-app")
    parser.add_argument("--one-dir", action="store_true")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    project = Path(args.project).expanduser().resolve()
    entry = (project / args.entry).resolve()
    if not project.is_dir():
        print(f"ERROR: project directory missing: {project}", file=sys.stderr)
        return 2
    if not entry.is_file():
        print(f"ERROR: entry point missing: {entry}", file=sys.stderr)
        return 2

    pyinstaller = shutil.which("pyinstaller")
    argv = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--name", args.name]
    argv.append("--onedir" if args.one_dir else "--onefile")
    argv.append(str(entry))
    print("Portable Python packaging plan")
    print(f"Project: {project}")
    print(f"Entry: {entry}")
    print("Checks:")
    print("- dependencies pinned")
    print("- asset paths use relative/application directories")
    print("- writable data stays outside read-only app files")
    print("- clean-profile launch")
    print("- no credentials or user data in artifact")
    print("- antivirus, upgrade and rollback review")
    if not args.apply:
        print("\nPreview only:")
        print(" ".join(argv))
        if pyinstaller is None:
            print("PyInstaller is not currently available.")
        return 0
    if pyinstaller is None:
        print("ERROR: PyInstaller not found. Install it only after dependency review.", file=sys.stderr)
        return 3
    command("PyInstaller", argv, project)
    print("\nNext: test dist/<name> in a clean Windows profile.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
