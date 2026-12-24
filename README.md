*If you want use ENG version then use [this README](https://github.com/ARS7236/json-toml-converter-nb/blob/main/README_EN.md) file.*
# Tomlify
Версия 2.5.2 - Глубокая Впадина-[Горячое Море]
# Инструмент для конвертирования JSON в TOML, TOML в JSON, CSV в JSON и JSON в CSV
## Как это использовать
- Загрузите `tomlify.exe` из раздела [releases](https://github.com/ARS7236/json-toml-converter-nb/releases/latest).
- Поместите исполняемый файл в одну папку с файлом для преобразования или указывайте пути к файлам явно.

### JSON в TOML
Выходной файл можно не указывать. Если его имя не указано, рядом с исходным JSON-файлом будет создан файл с расширением `.toml`.
```
tomlify.exe tomlify <content.json> [content.toml]
```

### TOML в JSON
Выходной файл также можно не указывать. Если его имя не указано, рядом с исходным TOML-файлом будет создан файл с расширением `.json`.
```text
tomlify.exe jsonify <content.toml> [content.json]
```

### CSV в JSON
CSV-файл должен содержать строку заголовков. Строки обрабатываются по одной, поэтому большие CSV-файлы не загружаются целиком в память.
```text
tomlify.exe csv2json <content.csv> [content.json]
```

### JSON в CSV
JSON-файл должен содержать массив объектов.
```text
tomlify.exe json2csv <content.json> [content.csv]
```

Для просмотра справки используйте `tomlify.exe --help <команда>`, где команда — `tomlify`, `jsonify`, `csv2json` или `json2csv`.

## Сборка
Чтобы собрать инструмент на своём ПК, используйте готовый скрипт `build.py`. Скрипт, главный файл и папка `modules` должны находиться вместе:
- `build.py`
- tomlify.py
- `modules/tomli_fry.py`
- `modules/csvify.py`

Скрипт сборки использует PyInstaller и включает оба модуля преобразования в исполняемый файл. После сборки готовый `tomlify.exe` помещается в корневую папку проекта, а временные файлы удаляются.

Откройте командную строку в папке проекта и выполните:
```
py build.py
```
Также можно дважды щёлкнуть по файлу `build.py`, чтобы запустить сборку.
И все сделано со сборкой. (^_^)
