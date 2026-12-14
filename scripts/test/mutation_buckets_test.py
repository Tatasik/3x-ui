#!/usr/bin/env python3
"""Tests for scripts/mutation_buckets.py: which buckets does mutation.yml actually run?

Run: python3 scripts/test/mutation_buckets_test.py
"""
import importlib.util
import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mutation_buckets", os.path.join(HERE, "..", "mutation_buckets.py"))
mb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mb)

MATRIX = """\
jobs:
  gremlins:
    strategy:
      matrix:
        include:
          - name: sub
            path: ./internal/sub/
          - { name: service-1, path: ./internal/web/service/, bucket: service-1, timeout: 300 }
          - { name: service-2, path: ./internal/web/service/, bucket: 'service-2', timeout: 300 } # trailing
          # - { name: service-3, path: ./internal/web/service/, bucket: service-3, timeout: 300 }
          - name: service-4
            bucket: "service-4"
"""
EXPECTED = {"service-1", "service-2", "service-4"}


class WorkflowBuckets(unittest.TestCase):
    def test_flow_quoted_and_block_entries_found_commented_job_ignored(self):
        # With PyYAML and with the fallback alike. The old fallback matched only a line that
        # consisted of `bucket: ...` alone, so it returned an empty set for flow entries.
        self.assertEqual(mb.workflow_buckets(MATRIX, use_yaml=True), EXPECTED)
        self.assertEqual(mb.workflow_buckets(MATRIX, use_yaml=False), EXPECTED)

    def test_repo_workflow_matches_manifest(self):
        want = set(mb.load()["buckets"])
        self.assertTrue(want)
        for use_yaml in (True, False):
            self.assertEqual(mb.workflow_buckets(use_yaml=use_yaml), want, f"use_yaml={use_yaml}")

    def test_disabled_job_makes_check_fail(self):
        m = mb.load()
        off = (open(mb.WORKFLOW).read()).replace("bucket: service-1,", "bucket: x1,")
        self.assertNotIn("service-1", mb.workflow_buckets(off, use_yaml=False))
        self.assertNotIn("service-1", mb.workflow_buckets(off, use_yaml=True))
        self.assertIn("service-1", m["buckets"])


if __name__ == "__main__":
    unittest.main()
