import json
import os

import tomli_w

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib


PROGRAM_NAME = "Tomlify"
VERSION = "v2.5.3 - Deep Cavern"
AUTHOR = "ars7236"
BUILD_DATE = "2026-09-26"


class JSONToTOMLConverter:
    def __init__(self):
        self.output_already_exists = False

    def clean_nulls(self, data):
        if isinstance(data, dict):
            return {k: self.clean_nulls(v) for k, v in data.items() if v is not None}
        elif isinstance(data, list):
            return [self.clean_nulls(v) for v in data if v is not None]
        return data

    def convert_json_to_toml(self, json_path: str, output_toml_path: str) -> None:
        self.output_already_exists = os.path.exists(output_toml_path)
        if not os.path.exists(json_path):
            print(f"Error: Target file '{json_path}' was not found.")
            return

        try:
            with open(json_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            print(f"Error: '{json_path}' is not valid JSON.")
            return
        if os.path.exists(output_toml_path):
            print(f"Warning: Output file '{output_toml_path}' already exists and will be overwritten.")

        data.pop("$schema", None)
        clean_data = self.clean_nulls(data)

        top_meta = {}
        if "@author" in clean_data:
            top_meta["@author"] = clean_data.pop("@author")
        if "@gv" in clean_data:
            top_meta["@gv"] = clean_data.pop("@gv")
        if "@version" in clean_data:
            top_meta["@version"] = clean_data.pop("@version")
        else:
            top_meta["@version"] = "1.0.0"
        if "@patches" in clean_data:
            top_meta["@patches"] = clean_data.pop("@patches")
        if "@categories" in clean_data:
            top_meta["@categories"] = clean_data.pop("@categories")
        if not top_meta:
            top_meta = None

        title_data = {"@title": clean_data.pop("@title")} if "@title" in clean_data else {}
        desc_data = {"@description": clean_data.pop("@description")} if "@description" in clean_data else {}

        meta_toml = tomli_w.dumps(top_meta) if top_meta else ""
        title_toml = tomli_w.dumps(title_data) if title_data else ""
        desc_toml = tomli_w.dumps(desc_data) if desc_data else ""
        remaining_toml = tomli_w.dumps(clean_data) if clean_data else ""

        header = (
            f"# This toml file was converted in {PROGRAM_NAME} program by {AUTHOR}\n"
            f"# {PROGRAM_NAME} version: {VERSION}\n"
            f"# Build date: {BUILD_DATE}\n"
            "# This file is generated from a JSON file and may not be perfect. Please check the output for any issues.\n"
            "# Use schema in your IDE: https://ext.nulls.gg/mods/schema/schema.json\n\n"
            "# This file is generated from a JSON file and may not be perfect. Please check the output for any issues.\n"
            "# Use schema in your IDE: https://ext.nulls.gg/mods/schema/schema.json\n\n"
        )

        final_content = header
        if meta_toml:
            final_content += meta_toml + "\n"
        if title_toml:
            final_content += title_toml + "\n"
        if desc_toml:
            final_content += desc_toml + "\n"
        if remaining_toml:
            final_content += remaining_toml

        with open(output_toml_path, "w", encoding="utf-8") as f:
            f.write(final_content)
        if self.output_already_exists:
            print(f"NOTE: {output_toml_path} has been overwritten.")
        print(f"Successfully converted '{json_path}' -> '{output_toml_path}'")


class TOMLToJSONConverter:
    def convert_toml_to_json(self, toml_path: str, output_json_path: str) -> None:
        if not os.path.exists(toml_path):
            print(f"Error: Target file '{toml_path}' was not found.")
            return

        try:
            with open(toml_path, "r", encoding="utf-8") as f:
                data = tomllib.loads(f.read())
        except Exception as e:
            print(f"Error: Failed to read '{toml_path}': {e}")
            return
        if os.path.exists(output_json_path):
            print(f"Warning: Output file '{output_json_path}' already exists and will be overwritten.")

        ordered_data = {}
        ordered_data["$schema"] = "https://ext.nulls.gg/mods/schema/schema.json"
        for key in ("@title", "@description", "@author", "@gv", "@version"):
            if key in data:
                ordered_data[key] = data.pop(key)
        ordered_data.update(data)

        json_content = json.dumps(ordered_data, indent=2, ensure_ascii=False)

        with open(output_json_path, "w", encoding="utf-8") as f:
            f.write(json_content)

        print(f"Successfully converted '{toml_path}' -> '{output_json_path}'")
