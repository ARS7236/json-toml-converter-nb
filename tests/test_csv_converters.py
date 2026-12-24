import csv
import json
import tempfile
import unittest
from pathlib import Path

from modules.csv_to_json import CSVToJSONConverter
from modules.json_to_csv import JSONToCSVConverter


class CSVConverterTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.directory = Path(self.temp_dir.name)

    def test_csv_to_json_handles_bom_quoted_cells_and_large_row_counts(self):
        csv_path = self.directory / "input.csv"
        json_path = self.directory / "output.json"
        with csv_path.open("w", encoding="utf-8-sig", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["name", "note", "index"])
            writer.writerow(["Zoë", "comma, and\nnewline", 0])
            writer.writerow(["large", "x" * 200_000, 1])
            writer.writerows((f"row-{i}", "value", i) for i in range(20_000))

        CSVToJSONConverter().convert_csv_to_json(str(csv_path), str(json_path))

        with json_path.open(encoding="utf-8") as input_file:
            data = json.load(input_file)
        self.assertEqual(len(data), 20_002)
        self.assertEqual(data[0], {"name": "Zoë", "note": "comma, and\nnewline", "index": "0"})
        self.assertEqual(len(data[1]["note"]), 200_000)
        self.assertEqual(data[-1]["name"], "row-19999")

    def test_json_to_csv_preserves_union_of_object_fields(self):
        json_path = self.directory / "input.json"
        csv_path = self.directory / "output.csv"
        json_path.write_text(
            json.dumps([{"name": "Ada", "active": True}, {"name": "Lin", "score": 4}]),
            encoding="utf-8",
        )

        JSONToCSVConverter().convert_json_to_csv(str(json_path), str(csv_path))

        with csv_path.open(encoding="utf-8", newline="") as input_file:
            rows = list(csv.DictReader(input_file))
        self.assertEqual(list(rows[0]), ["name", "active", "score"])
        self.assertEqual(rows, [
            {"name": "Ada", "active": "True", "score": ""},
            {"name": "Lin", "active": "", "score": "4"},
        ])


if __name__ == "__main__":
    unittest.main()
