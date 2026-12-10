#!/usr/bin/env python3
"""Static, local-first audit for web, PHP, SQL and Python projects."""

import argparse
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


TEXT_SUFFIXES = {
    ".html", ".htm", ".css", ".js", ".mjs", ".jsx", ".ts", ".tsx",
    ".php", ".sql", ".py", ".json", ".xml", ".md", ".yml", ".yaml",
}
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "dist", "build", "__pycache__"}
LOCAL_URL_RE = re.compile(r"""(?:"|')([^"'#]+)(?:["'])""")


def source_files(root):
    for path in root.rglob("*"):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def rel(path, root):
    return path.relative_to(root).as_posix()


def finding(category, severity, file, line=None, detail="", recommendation=""):
    item = {"category": category, "severity": severity, "file": file, "detail": detail}
    if line:
        item["line"] = line
    if recommendation:
        item["recommendation"] = recommendation
    return item


def line_number(text, offset):
    return text.count("\n", 0, offset) + 1


def audit(root):
    findings = []
    files = [p for p in source_files(root)]
    html_files = [p for p in files if p.suffix.lower() in {".html", ".htm", ".php"}]

    for path in html_files:
        text = path.read_text(encoding="utf-8", errors="replace")
        source = rel(path, root)

        ids = re.findall(r'\bid\s*=\s*["\']([^"\']+)["\']', text, re.I)
        seen = set()
        for item_id in ids:
            if item_id in seen:
                findings.append(finding("html-duplicate-id", "medium", source,
                                        detail=f"Duplicate id '{html.escape(item_id)}'",
                                        recommendation="Use one unique id per element."))
            seen.add(item_id)

        for match in re.finditer(r"<(?:img|script|link)\b[^>]*>", text, re.I):
            tag = match.group(0)
            attrs = re.findall(r'([a-zA-Z:-]+)\s*=\s*["\']([^"\']+)["\']', tag)
            attrs = dict((name.lower(), value) for name, value in attrs)
            if tag.lower().startswith("<img") and "alt" not in attrs:
                findings.append(finding("html-accessibility", "medium", source,
                                        line_number(text, match.start()),
                                        "Image has no alt attribute.",
                                        "Add meaningful alt text or alt=\"\" for decorative images."))
            if tag.lower().startswith("<img") and "src" in attrs:
                check_local_asset(root, path, attrs["src"], source, findings)
            if tag.lower().startswith("<script") and "src" in attrs:
                check_local_asset(root, path, attrs["src"], source, findings)
            if tag.lower().startswith("<link") and attrs.get("rel", "").lower() == "stylesheet":
                href = attrs.get("href")
                if href:
                    check_local_asset(root, path, href, source, findings)

        for match in re.finditer(r"<(?:a|area)\b[^>]*\bhref\s*=\s*[\"']([^\"']+)", text, re.I):
            href = match.group(1).strip()
            check_local_asset(root, path, href, source, findings)

        for match in re.finditer(r"(?i)<form\b[^>]*>", text):
            tag = match.group(0)
            if not re.search(r"\baction\s*=|\bmethod\s*=", tag):
                findings.append(finding("html-form", "low", source,
                                        line_number(text, match.start()),
                                        "Form lacks explicit action or method.",
                                        "Declare the intended form action and method."))

    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        source = rel(path, root)

        if path.suffix.lower() == ".css":
            audit_css(root, path, text, source, findings)
        elif path.suffix.lower() in {".js", ".mjs", ".jsx", ".ts", ".tsx"}:
            audit_javascript(root, path, text, source, findings)
        elif path.suffix.lower() == ".php":
            audit_php(path, text, source, findings)
        elif path.suffix.lower() == ".sql":
            audit_sql(path, text, source, findings)
        elif path.suffix.lower() == ".py":
            audit_python(path, text, source, findings)

    findings.sort(key=lambda item: (item["severity"], item["category"], item["file"]))
    severity_rank = {"high": 0, "medium": 1, "low": 2}
    findings.sort(key=lambda item: severity_rank.get(item["severity"], 3))
    return findings


def check_local_asset(root, source_path, target, source, findings):
    if not target or target.startswith(("data:", "javascript:", "mailto:", "tel:", "#")):
        return
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return
    target_path = parsed.path.replace("/", "\\") if sys.platform.startswith("win") else parsed.path
    target_path = target_path.lstrip("\\/")
    candidate = (source_path.parent / target_path).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return
    if not candidate.exists():
        findings.append(finding("broken-local-reference", "high", source,
                                detail=f"Reference target not found: {target}",
                                recommendation="Fix or remove the broken reference and verify the resolved path."))


def audit_css(root, path, text, source, findings):
    stack = 0
    for index, char in enumerate(text):
        if char == "{":
            stack += 1
        elif char == "}":
            stack -= 1
            if stack < 0:
                findings.append(finding("css-syntax", "high", source,
                                        line_number(text, index), "Unexpected closing brace.",
                                        "Repair the stylesheet block structure."))
                stack = 0
    if stack:
        findings.append(finding("css-syntax", "high", source,
                                detail="Unclosed CSS block detected.",
                                recommendation="Balance CSS braces and check generated CSS output."))
    for match in re.finditer(r"url\(\s*['\"]?([^)'\"\s]+)", text, re.I):
        check_local_asset(root, path, match.group(1), source, findings)


def audit_javascript(root, path, text, source, findings):
    if text.count("(") != text.count(")"):
        findings.append(finding("javascript-syntax", "medium", source,
                                detail="Unbalanced parentheses detected.",
                                recommendation="Review generated JavaScript and run the project syntax/test checker."))
    for match in re.finditer(r"\b(?:fetch|XMLHttpRequest|axios)\b", text):
        if "catch" not in text[max(0, match.start() - 500):match.end() + 1500]:
            findings.append(finding("javascript-network-error-handling", "medium", source,
                                    line_number(text, match.start()),
                                    "Network call has no nearby catch/try pattern.",
                                    "Add loading, timeout and user-visible error handling."))


def audit_php(path, text, source, findings):
    for match in re.finditer(r"(?:SELECT|INSERT|UPDATE|DELETE).*?\$\w+", text, re.I | re.S):
        findings.append(finding("php-sql-risk", "high", source,
                                line_number(text, match.start()),
                                "SQL text appears to contain an interpolated PHP variable.",
                                "Use prepared statements with bound parameters and review all SQL inputs."))
    if re.search(r"\b(eval|exec|shell_exec|passthru)\s*\(", text, re.I):
        findings.append(finding("php-command-execution", "high", source,
                                detail="Dynamic command execution function detected.",
                                recommendation="Avoid shell execution or strictly allowlist arguments and use safe APIs."))
    if re.search(r"\$_(?:GET|POST|REQUEST)\b", text) and not re.search(r"\b(?:filter_input|htmlspecialchars|prepare)\b", text):
        findings.append(finding("php-input-validation", "medium", source,
                                detail="External input may be used without an obvious validation/escaping/prepare pattern.",
                                recommendation="Validate server-side inputs and escape or bind before use."))


def audit_sql(path, text, source, findings):
    for match in re.finditer(r"\bDROP\s+(?:TABLE|DATABASE)\b", text, re.I):
        findings.append(finding("sql-destructive-operation", "high", source,
                                line_number(text, match.start()),
                                "Destructive DROP statement found.",
                                "Require explicit approval and provide backup and rollback steps."))
    if re.search(r"\bDELETE\s+FROM\b(?!.*\bWHERE\b)", text, re.I):
        findings.append(finding("sql-destructive-operation", "high", source,
                                detail="DELETE without WHERE may affect all rows.",
                                recommendation="Restrict the deletion and verify the target in a transaction."))


def audit_python(path, text, source, findings):
    for match in re.finditer(r"\b(?:eval|exec)\s*\(", text):
        findings.append(finding("python-dynamic-execution", "high", source,
                                line_number(text, match.start()),
                                "eval/exec dynamic execution detected.",
                                "Replace with explicit parsing or allowlisted operations."))
    if re.search(r"(?i)(?:password|secret|api[_-]?key)\s*=\s*[\"'][^\"']+[\"']", text):
        findings.append(finding("python-hardcoded-secret", "high", source,
                                detail="Potential hardcoded credential detected.",
                                recommendation="Use environment variables or a secrets manager and rotate the credential."))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--fail-on", choices=("none", "low", "medium", "high"), default="high")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR: not a directory: {root}", file=sys.stderr)
        return 2
    findings = audit(root)

    if args.format == "json":
        report = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "root": str(root),
            "finding_count": len(findings),
            "findings": findings,
        }
        print(json.dumps(report, indent=2))
    else:
        print(f"Audit root: {root}")
        print(f"Findings: {len(findings)}")
        for item in findings:
            location = item["file"] + (f":{item['line']}" if item.get("line") else "")
            print(f"- [{item['severity'].upper()}] {item['category']} {location}: {item['detail']}")
            if item.get("recommendation"):
                print(f"  Fix: {item['recommendation']}")

    rank = {"low": 1, "medium": 2, "high": 3}
    threshold = rank.get(args.fail_on, 3)
    if args.fail_on != "none" and any(rank.get(item["severity"], 0) >= threshold for item in findings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
