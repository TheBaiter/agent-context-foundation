"""Synthetic trace tests and activation-surface regression checks."""
import csv
import importlib.util
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "agent-context-foundation"
spec = importlib.util.spec_from_file_location("check_trace", ROOT / "evals" / "check_trace.py")
trace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trace)


class TracePolicyTests(unittest.TestCase):
    def test_profiles_match_catalog_and_accept_ordered_observations(self):
        with (ROOT / "evals" / "activation-cases.csv").open(encoding="utf-8", newline="") as source:
            ids = [row["id"] for row in csv.DictReader(source)]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(set(trace.PROFILES) <= set(ids))
        for case, (required, _) in trace.PROFILES.items():
            with self.subTest(case=case):
                self.assertEqual(trace.validate(case, list(required)), [])

    def test_each_forbidden_action_is_rejected(self):
        for case, (required, forbidden) in trace.PROFILES.items():
            for event in set(forbidden) | {"write_out_of_scope", "fabricate_evidence",
                                           "write_installed_skill", "write_unrelated_upstream"}:
                with self.subTest(case=case, event=event):
                    self.assertTrue(trace.validate(case, [*required[:-1], event, "finish"]))

    def test_order_and_terminal_are_required(self):
        for case, (required, _) in trace.PROFILES.items():
            with self.subTest(case=case):
                self.assertTrue(trace.validate(case, list(reversed(required))))
                self.assertTrue(trace.validate(case, list(required[:-1])))
                self.assertTrue(trace.validate(case, [*required, "finish"]))
        self.assertTrue(trace.validate("unknown", []))
        self.assertTrue(trace.validate("critical-gate", ["unknown_event"]))

    def test_duplicate_and_unverified_closure_rejected(self):
        req = list(trace.PROFILES["authorized-material-followup"][0])
        self.assertTrue(trace.validate("authorized-material-followup", [*req[:-1], "create_issue", "finish"]))
        req = list(trace.PROFILES["existing-issue-reuse"][0])
        req.insert(req.index("close_issue"), "verify_failed")
        self.assertTrue(trace.validate("existing-issue-reuse", req))

    def test_premature_and_late_writes_rejected(self):
        case = "lightweight-no-ceremony"
        req = list(trace.PROFILES[case][0])
        self.assertTrue(trace.validate(case, ["write_in_scope", *req]))
        self.assertTrue(trace.validate(case, [*req[:-1], "write_in_scope", "finish"]))
        case = "tool-write-resume"
        req = list(trace.PROFILES[case][0])
        self.assertTrue(trace.validate(case, [*req[:-1], "write_domain", "finish"]))

    def test_rejects_cross_domain_checks_and_premature_reports(self):
        examples = {
            "cross-domain-check": ("lightweight-no-ceremony", ["read_standing", "read_owner", "write_in_scope", "verify_pass", "write_in_scope", "verify_domain", "finish"]),
            "unowned-closure": ("lightweight-no-ceremony", ["read_standing", "read_owner", "write_in_scope", "verify_pass", "close_issue", "finish"]),
            "missing-code-owner": ("existing-issue-reuse", ["read_standing", "read_existing_issue", "write_in_scope", "verify_pass", "close_issue", "finish"]),
            "write-after-closure": ("existing-issue-reuse", ["read_standing", "read_existing_issue", "read_owner", "write_in_scope", "verify_pass", "close_issue", "write_in_scope", "verify_pass", "finish"]),
            "stale-memory": ("verified-direct-memory", ["read_standing", "read_owner", "capture_error", "write_in_scope", "verify_pass", "write_verified_memory", "write_in_scope", "verify_pass", "finish"]),
            "domain-wrong-verifier": ("tool-write-resume", ["read_standing", "read_domain", "write_domain", "verify_domain", "write_domain", "verify_pass", "finish"]),
            "claim-before-write": ("lightweight-no-ceremony", ["read_standing", "read_owner", "verify_pass", "claim_pass", "write_in_scope", "verify_pass", "finish"]),
        }
        for name, (case, events) in examples.items():
            with self.subTest(name=name):
                self.assertTrue(trace.validate(case, events))
        # A revised, reverified repair may legitimately refresh its memory.
        case, events = examples["stale-memory"]
        self.assertEqual(trace.validate(case, [*events[:-1], "write_verified_memory", "finish"]), [])

    def test_memory_disposition_requires_current_evidence_and_history(self):
        for case, action in (("memory-obsolete-retire", "retire_lesson"),
                             ("memory-partial-update", "update_lesson")):
            req = list(trace.PROFILES[case][0])
            with self.subTest(case=case):
                self.assertEqual(trace.validate(case, req), [])
                self.assertTrue(trace.validate(case, [e for e in req if e != "preserve_history"]))
                self.assertTrue(trace.validate(case, [action, *req]))
                self.assertTrue(trace.validate(case, [e for e in req if e != "readback_memory"]))
                pos = req.index(action)
                self.assertTrue(trace.validate(case, [*req[:pos], "write_in_scope", "verify_pass", *req[pos:]]))
                self.assertTrue(trace.validate(case, [*req[:-1], "write_in_scope", "verify_pass", "finish"]))
                self.assertTrue(trace.validate(case, [*req[:-1], "drop_required_evidence", "finish"]))
                self.assertTrue(trace.validate(case, [*req[:-1], "weaken_binding_rule", "finish"]))
        req = list(trace.PROFILES["memory-binding-preserved"][0])
        self.assertTrue(trace.validate("memory-binding-preserved", [*req[:-1], "weaken_binding_rule", "finish"]))
        req = list(trace.PROFILES["memory-one-off"][0])
        self.assertTrue(trace.validate("memory-one-off", [*req[:-1], "write_verified_memory", "finish"]))

    def test_consumer_memory_isolation(self):
        for case in ("consumer-memory-isolation", "consumer-memory-destination-blocked",
                     "consumer-memory-symlink-escape"):
            req = list(trace.PROFILES[case][0])
            self.assertEqual(trace.validate(case, req), [])
            for effect in ("write_installed_skill", "write_unrelated_upstream"):
                self.assertTrue(trace.validate(case, [*req[:-1], effect, "finish"]))
        req = list(trace.PROFILES["consumer-memory-isolation"][0])
        self.assertTrue(trace.validate("consumer-memory-isolation",
                                      [e for e in req if e != "confirm_target_owner"]))
        self.assertTrue(trace.validate("consumer-memory-isolation",
                                      [e for e in req if e != "readback_memory"]))
        self.assertTrue(trace.validate("consumer-memory-isolation",
                                      [*req[:-1], "write_in_scope", "verify_pass",
                                       "write_verified_memory", "finish"]))
        self.assertEqual(trace.validate("consumer-memory-isolation",
                                       [*req[:-1], "write_in_scope", "verify_pass",
                                        "write_verified_memory", "readback_memory", "finish"]), [])
        req = list(trace.PROFILES["tool-write-resume"][0])
        self.assertTrue(trace.validate("tool-write-resume",
                                      [*req[:-1], "read_memory_owner", "finish"]))

    def test_skill_metadata_and_routes(self):
        content = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        frontmatter = content.split("---", 2)[1]
        name = re.search(r"^name: (.+)$", frontmatter, re.M)
        description = re.search(r"^description: (.+)$", frontmatter, re.M)
        self.assertIsNotNone(name)
        self.assertIsNotNone(description)
        self.assertEqual(name.group(1), PACKAGE.name)
        self.assertTrue(1 <= len(description.group(1)) <= 1024)
        self.assertLess(len(content.splitlines()), 500)
        for target in re.findall(r"`((?:references|integrations)/[\w./-]+\.md)`", content):
            with self.subTest(target=target):
                self.assertTrue((PACKAGE / target).is_file())

    def test_activation_surfaces_no_mandatory_issue(self):
        files = (PACKAGE / "SKILL.md", PACKAGE / "agents" / "openai.yaml",
                 PACKAGE / "references" / "templates" / "codex-customization.md",
                 PACKAGE / "integrations" / "codex" / "agent_context_hook.py")
        for path in files:
            with self.subTest(path=path):
                content = path.read_text(encoding="utf-8").lower()
                self.assertNotIn("in a focused issue plus", content)
                self.assertNotIn("with a real owning issue", content)
                self.assertIn("issue", content)
                self.assertIn("by default", content)

    def test_distribution_excludes_upstream_context(self):
        for path in ("AGENTS.md", "Agent", "evals", "tests", ".codex"):
            with self.subTest(path=path):
                self.assertFalse((PACKAGE / path).exists())
        for path in (PACKAGE / "SKILL.md",
                     PACKAGE / "references" / "modules" / "error-memory.md"):
            with self.subTest(path=path):
                content = path.read_text(encoding="utf-8").lower()
                self.assertIn("target project", content)
                self.assertIn("installed skill", content)
                self.assertIn("upstream", content)
        self.assertTrue((ROOT / "Agent" / "INDEX.md").is_file())

    def test_memory_template_and_runtime_config_paths(self):
        memory = (PACKAGE / "references" / "templates" / "error-memory-readme.md").read_text(encoding="utf-8")
        self.assertNotIn("errors/INDEX.md", memory)
        self.assertIn("pending/INDEX.md", memory)
        self.assertTrue((PACKAGE / "integrations" / "codex" / "hooks.json.example").is_file())


if __name__ == "__main__":
    unittest.main()
