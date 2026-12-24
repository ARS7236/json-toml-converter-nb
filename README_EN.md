# Tomlify
## A tool that converts JSON, TOML, and CSV files

This tool is intended for Null's Brawl Mods modders who need to convert their `content.json` files to `content.toml`, or convert TOML files back to JSON. It also supports CSV-to-JSON and JSON-to-CSV conversions.

I know, that's useless and why would you needed it, but who want's it? 
(me just because im bored).

Current version is 2.5.2 Deep Cavern-[Hot Sea]

## How to use it
- Download `tomlify.exe` from latest [release](https://github.com/ARS7236/json-toml-converter-nb/releases/latest).
- Place the executable in the same folder as the file you want to convert, or provide file paths explicitly.

### JSON to TOML
The output file is optional. If omitted, a `.toml` file is created next to the input JSON file.
```
tomlify.exe tomlify <content.json> [content.toml]
```

### TOML to JSON
The output file is optional. If omitted, a `.json` file is created next to the input TOML file.
```text
tomlify.exe jsonify <content.toml> [content.json]
```

### CSV to JSON
CSV input must have a header row. Rows are streamed into a JSON array, so large CSV files do not need to be held in memory.
```text
tomlify.exe csv2json <content.csv> [content.json]
```

### JSON to CSV
JSON input must be an array of objects.
```text
tomlify.exe json2csv <content.json> [content.csv]
```

For help, use `tomlify.exe --help <command>`, where command is `tomlify`, `jsonify`, `csv2json`, or `json2csv`.

## Build
To build the tool on your PC, use the included `build.py` script. Keep the script, the entry point, and the `modules` folder together:
- `build.py`
- tomlify.py
- `modules/json_to_toml.py`
- `modules/toml_to_json.py`
- `modules/csv_to_json.py`
- `modules/json_to_csv.py`

The build script uses PyInstaller and includes all converter modules in the executable. It places the finished `tomlify.exe` in the project root and removes temporary build files.

Open a command prompt in the project folder and run:
```
py build.py
```
You can also double-click `build.py` to start the build.
And done with the build. (^_^)
