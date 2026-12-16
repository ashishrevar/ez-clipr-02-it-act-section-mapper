import unittest
from tools.it_act_mapper import suggest_sections


class TestItAct(unittest.TestCase):
    def test_mapper(self):
        self.assertIn("66D", suggest_sections(["phishing", "impersonation"]))
        self.assertIn("66C", suggest_sections(["stolen token", "password"]))


if __name__ == "__main__":
    unittest.main()
