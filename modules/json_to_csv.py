import csv
import json
import os


class JSONToCSVConverter:
    def convert_json_to_csv(self, json_path: str, output_csv_path: str) -> None:
        if not os.path.exists(json_path):
            print(f"Error: Target file '{json_path}' was not found.")
            return

        try:
            with open(json_path, "r", encoding="utf-8") as input_file:
                data = json.load(input_file)
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            print(f"Error: Failed to read '{json_path}': {error}")
            return

        if not isinstance(data, list) or any(not isinstance(row, dict) for row in data):
            print(f"Error: '{json_path}' must contain a JSON array of objects.")
            return

        fieldnames = list(dict.fromkeys(key for row in data for key in row))
        if os.path.exists(output_csv_path):
            print(f"Warning: Output file '{output_csv_path}' already exists and will be overwritten.")

        try:
            with open(output_csv_path, "w", encoding="utf-8", newline="") as output_file:
                if fieldnames:
                    writer = csv.DictWriter(output_file, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(data)
        except OSError as error:
            print(f"Error: Failed to write '{output_csv_path}': {error}")
            return

        print(f"Successfully converted '{json_path}' -> '{output_csv_path}'")
