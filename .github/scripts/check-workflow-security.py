#!/usr/bin/env python3
"""Check changed GitHub Actions workflows for basic privilege and pinning rules."""

import re
import subprocess
import sys
from pathlib import Path


WORKFLOW_DIR = ".github/workflows"
WORKFLOW_SUFFIXES = {".yml", ".yaml"}
SHA_REFERENCE = re.compile(r".+@[0-9a-fA-F]{40}\Z")
DOCKER_DIGEST = re.compile(r".+@sha256:[0-9a-fA-F]{64}\Z")


def validate_workflow_text(text):
    """Return policy violations found in a workflow's YAML source."""
    violations = []
    if not re.search(r"^permissions\s*:", text, re.MULTILINE):
        violations.append("missing an explicit top-level permissions declaration")

    for line_number, line in enumerate(text.splitlines(), start=1):
        permission = re.match(
            r"^\s*permissions\s*:\s*(read-all|write-all)\s*(?:#.*)?$", line
        )
        if permission:
            violations.append(
                f"line {line_number}: permissions must not use {permission.group(1)}"
            )

        action = re.match(r"^\s*(?:-\s*)?uses\s*:\s*(\S+)", line)
        if not action:
            continue

        reference = action.group(1).strip("\"'")
        if reference.startswith("./"):
            continue
        if reference.startswith("docker://"):
            pinned = bool(DOCKER_DIGEST.fullmatch(reference.removeprefix("docker://")))
        else:
            pinned = bool(SHA_REFERENCE.fullmatch(reference))

        if not pinned:
            violations.append(
                f"line {line_number}: action reference must use an immutable "
                f"commit SHA (or container digest): {reference}"
            )

    return violations


def changed_workflows(base_sha, head_sha):
    result = subprocess.run(
        [
            "git",
            "diff",
            "--name-only",
            "--diff-filter=ACMRT",
            base_sha,
            head_sha,
            "--",
            WORKFLOW_DIR,
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return [
        Path(name)
        for name in result.stdout.splitlines()
        if Path(name).suffix in WORKFLOW_SUFFIXES
    ]


def main(argv):
    if len(argv) != 3:
        print(
            "usage: check-workflow-security.py BASE_SHA HEAD_SHA",
            file=sys.stderr,
        )
        return 2

    try:
        workflows = changed_workflows(argv[1], argv[2])
    except subprocess.CalledProcessError as error:
        print(f"git diff failed: {error.stderr.strip()}", file=sys.stderr)
        return 1

    failures = 0
    for workflow in workflows:
        if not workflow.is_file():
            continue
        violations = validate_workflow_text(workflow.read_text(encoding="utf-8"))
        if violations:
            failures += len(violations)
            for violation in violations:
                print(f"{workflow}: {violation}")
        else:
            print(f"{workflow}: OK")

    if failures:
        print(f"Workflow security check failed with {failures} violation(s).")
        return 1
    if not workflows:
        print("No changed workflow files to validate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
