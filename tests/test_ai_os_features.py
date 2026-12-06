import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.core.ai_os_features import AIOSFeatureSuite


class TestAIOSFeatureSuite(unittest.TestCase):
    def setUp(self):
        root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.suite = AIOSFeatureSuite(root)

    def test_password_and_crypto(self):
        pwd = self.suite.generate_password(20, True)
        self.assertEqual(len(pwd["password"]), 20)
        sha = self.suite.crypto_transform("ai-os", "sha256")
        self.assertEqual(len(sha["result"]), 64)
        enc = self.suite.crypto_transform("merhaba", "b64encode")["result"]
        dec = self.suite.crypto_transform(enc, "b64decode")["result"]
        self.assertEqual(dec, "merhaba")

    def test_json_regex_and_units(self):
        j = self.suite.format_json('{"a":1}')
        self.assertTrue(j["valid"])
        r = self.suite.test_regex(r"\d+", "v2.1.0 build 42")
        self.assertEqual(r["matches"], ["2", "1", "0", "42"])
        u = self.suite.convert_units(2, "GB", "MB")
        self.assertEqual(u["result"], 2048.0)

    def test_notes_pomodoro_theme_and_diagnostics(self):
        n = self.suite.add_note("Test", "AI OS notu")
        self.assertEqual(n["total"], 1)
        p = self.suite.set_pomodoro("start", 25)
        self.assertTrue(p["pomodoro"]["active"])
        t = self.suite.set_theme("emerald-core")
        self.assertEqual(t["accent"], "#00ffb3")
        self.assertEqual(len(self.suite.get_prompt_templates()), 4)
        self.assertEqual(len(self.suite.get_shortcuts()), 4)
        exp = self.suite.export_memory({"interaction_count": 3, "learned_rules": ["kural 1"]})
        self.assertEqual(exp["rules_count"], 1)


if __name__ == "__main__":
    unittest.main()
