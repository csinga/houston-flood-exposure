import json
from pathlib import Path
import unittest

import exposure as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_partial_cell(self):
        r=model.analyze(self.sample)["base"][0]
        self.assertEqual(r["wet_m2"],25)
        self.assertEqual(r["mean_known_m"],.05)

    def test_nodata(self):
        r=model.analyze(self.sample)["base"][-1]
        self.assertEqual(r["unknown_m2"],100)
        self.assertIsNone(r["max_m"])

    def test_touch(self):
        self.assertEqual(model.overlap(10,20,0,10),0)


if __name__ == "__main__":
    unittest.main()
