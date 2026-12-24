import json
import tempfile
import unittest
from pathlib import Path

from modules.tomli_fry import JSONToTOMLConverter, TOMLToJSONConverter


class TOMLConverterTests(unittest.TestCase):
    def test_json_toml_json_conversion_uses_both_converters(self):
        with tempfile.TemporaryDirectory() as directory:
            json_path = Path(directory) / "input.json"
            toml_path = Path(directory) / "output.toml"
            round_trip_path = Path(directory) / "round-trip.json"
            json_path.write_text(
                json.dumps({
                    "@title": "Example",
                    "@version": "2.0.0",
                    "settings": {"enabled": True},
                }),
                encoding="utf-8",
            )

            JSONToTOMLConverter().convert_json_to_toml(str(json_path), str(toml_path))
            TOMLToJSONConverter().convert_toml_to_json(str(toml_path), str(round_trip_path))

            result = json.loads(round_trip_path.read_text(encoding="utf-8"))
            self.assertEqual(result["@title"], "Example")
            self.assertEqual(result["@version"], "2.0.0")
            self.assertEqual(result["settings"], {"enabled": True})


if __name__ == "__main__":
    unittest.main()
