import unittest
from app import release_decision

class DemoTest(unittest.TestCase):
    def test_hold_without_approval(self):
        self.assertEqual(release_decision({"requirements": True, "validation": True})["decision"], "hold")
    def test_ready(self):
        self.assertEqual(release_decision(dict.fromkeys(["requirements", "validation", "owner_approval"], True))["decision"], "ready")

if __name__ == '__main__':
    unittest.main()
