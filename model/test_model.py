import json
from pathlib import Path
import unittest

from jsonschema import ValidationError
from validate import validate


class GraphTest(unittest.TestCase):
    def test_examples(self):
        graph = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf-8"))
        validate(graph)
        for key, field, value, error in [
            ("trip", "proposal", "missing", ValueError),
            ("trip", "proposal", "bus", ValueError),
            ("bridge", "toProposal", "bus.plan", ValueError),
            ("test", "better", "maybe", ValidationError),
            ("bread.plan", "assumptions", [42], ValidationError),
        ]:
            with self.subTest(key=key, field=field):
                record = graph["records"][key]
                old = record[field]
                record[field] = value
                with self.assertRaises(error):
                    validate(graph)
                record[field] = old


if __name__ == "__main__":
    unittest.main()
