import csv
import json
import os
import sys


class CSVToJSONConverter:
    def convert_csv_to_json(self, csv_path: str, output_json_path: str) -> None:
        if not os.path.exists(csv_path):
            print(f"Error: Target file '{csv_path}' was not found.")
            return

        if os.path.exists(output_json_path):
            print(f"Warning: Output file '{output_json_path}' already exists and will be overwritten.")

        previous_field_size_limit = csv.field_size_limit()
        try:
            csv.field_size_limit(sys.maxsize)
            with open(csv_path, "r", encoding="utf-8-sig", newline="") as input_file:
                reader = csv.DictReader(input_file)
                with open(output_json_path, "w", encoding="utf-8") as output_file:
                    output_file.write("[")
                    first_row = True
                    for row_number, row in enumerate(reader, start=1):
                        if None in row:
                            raise ValueError(f"CSV row {row_number + 1} has more fields than the header.")
                        if not first_row:
                            output_file.write(",")
                        output_file.write("\n  ")
                        json.dump(row, output_file, ensure_ascii=False)
                        first_row = False
                    if not first_row:
                        output_file.write("\n")
                    output_file.write("]\n")
        except (OSError, UnicodeError, csv.Error, ValueError) as error:
            print(f"Error: Failed to convert '{csv_path}': {error}")
            return
        finally:
            csv.field_size_limit(previous_field_size_limit)

        print(f"Successfully converted '{csv_path}' -> '{output_json_path}'")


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
