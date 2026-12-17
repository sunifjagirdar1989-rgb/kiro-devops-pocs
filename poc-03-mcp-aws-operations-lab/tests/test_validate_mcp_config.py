import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_mcp_config import validate

GOOD = {"mcpServers": {"aws-readonly": {"command": "uvx",
        "env": {"AWS_PROFILE": "<your-readonly-profile>"},
        "autoApprove": ["aws___call_aws_readonly"]}}}

class TestValidate(unittest.TestCase):
    def test_good_config_passes(self): self.assertEqual(validate(GOOD), [])
    def test_wildcard_autoapprove_blocked(self):
        bad = {"mcpServers": {"x": {"autoApprove": ["*"]}}}
        self.assertTrue(validate(bad))
    def test_real_key_blocked(self):
        bad = {"mcpServers": {"x": {"env": {"AWS_SECRET_ACCESS_KEY": "realvalue123"}}}}
        self.assertTrue(validate(bad))
    def test_missing_servers_blocked(self): self.assertTrue(validate({}))

if __name__ == "__main__": unittest.main()
