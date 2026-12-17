import unittest
from grounding import evaluate
class GroundingTests(unittest.TestCase):
    corpus = {"policy": "Refunds expire after 30 days."}
    def test_supported_quote(self):
        self.assertTrue(evaluate({"status":"answer","claims":[{"source":"policy","quote":"30 days"}]}, self.corpus))
    def test_invented_evidence(self):
        self.assertFalse(evaluate({"status":"answer","claims":[{"source":"policy","quote":"90 days"}]}, self.corpus))
        self.assertFalse(evaluate({"status":"answer","claims":[{"source":"fake","quote":"30 days"}]}, self.corpus))
    def test_abstain_and_malformed(self):
        self.assertTrue(evaluate({"status":"abstain","claims":[]}, self.corpus))
        self.assertFalse(evaluate({"status":"answer","claims":[None]}, self.corpus))
if __name__ == "__main__":
    unittest.main()
