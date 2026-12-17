import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from pr_guardrails import scan_text

class TestGuardrails(unittest.TestCase):
    def test_detects_aws_key(self):
        f = scan_text('key = "AKIA' + "A" * 16 + '"')
        self.assertTrue(any(k == "SECRET" for _, _, k, _ in f))
    def test_detects_world_open_ingress(self):
        f = scan_text('ingress { cidr_blocks = ["0.0.0.0/0"] }')
        self.assertTrue(f)
    def test_route_table_cidr_allowed(self):
        self.assertEqual(scan_text('route { cidr_block = "0.0.0.0/0" }'), [])
    def test_unpinned_action_flagged_pinned_ok(self):
        self.assertTrue(scan_text("uses: actions/checkout@v4"))
        self.assertEqual(scan_text("uses: actions/checkout@" + "a" * 40), [])
    def test_todo_needs_issue_ref(self):
        self.assertTrue(scan_text("# TODO fix later"))
        self.assertEqual(scan_text("# TODO(#42) fix later"), [])
    def test_clean_text_passes(self):
        self.assertEqual(scan_text("resource \"aws_vpc\" \"this\" {}"), [])

if __name__ == "__main__":
    unittest.main()
