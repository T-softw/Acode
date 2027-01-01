#!/usr/bin/env python3
"""Unit tests for check-workflow-security.py."""

import runpy
import unittest
from pathlib import Path


CHECKER = runpy.run_path(
    str(Path(__file__).with_name("check-workflow-security.py"))
)
validate_workflow_text = CHECKER["validate_workflow_text"]


class WorkflowSecurityTests(unittest.TestCase):
    def test_accepts_scoped_permissions_pinned_actions_and_local_actions(self):
        workflow = """\
permissions:
  contents: read
jobs:
  check:
    steps:
      - uses: actions/checkout@0123456789abcdef0123456789abcdef01234567 # v4
      - uses: ./.github/actions/local-check
"""
        self.assertEqual(validate_workflow_text(workflow), [])

    def test_requires_explicit_top_level_permissions(self):
        violations = validate_workflow_text(
            "jobs:\n  check:\n    permissions:\n      contents: read\n"
        )
        self.assertIn(
            "missing an explicit top-level permissions declaration", violations
        )

    def test_rejects_broad_permissions_at_any_level(self):
        workflow = """\
permissions: read-all
jobs:
  check:
    permissions: write-all
"""
        violations = validate_workflow_text(workflow)
        self.assertEqual(len(violations), 2)
        self.assertTrue(any("read-all" in item for item in violations))
        self.assertTrue(any("write-all" in item for item in violations))

    def test_rejects_mutable_and_expression_action_references(self):
        workflow = """\
permissions:
  contents: read
steps:
  - uses: actions/checkout@v4
  - uses: ${{ inputs.action }}
"""
        violations = validate_workflow_text(workflow)
        self.assertEqual(len(violations), 2)
        self.assertTrue(all("immutable commit SHA" in item for item in violations))

    def test_requires_container_digest_for_docker_actions(self):
        workflow = """\
permissions: {}
steps:
  - uses: docker://example.test/action:latest
"""
        violations = validate_workflow_text(workflow)
        self.assertEqual(len(violations), 1)
        self.assertIn("container digest", violations[0])


if __name__ == "__main__":
    unittest.main()
