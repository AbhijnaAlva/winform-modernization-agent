from pathlib import Path

from parser import find_designer_files
from parser import read_file

from react_generator import generate_react

LEGACY_PROJECT = r"D:\InventoryManagementSystem"

OUTPUT = Path("output")

OUTPUT.mkdir(exist_ok=True)

files = find_designer_files(LEGACY_PROJECT)

for file in files:

    if "Resources.Designer" in str(file):
        continue

    if "Settings.Designer" in str(file):
        continue

    print(f"Processing {file.name}")

    designer_code = read_file(file)

    react_code = generate_react(designer_code)

    output_file = OUTPUT / f"{file.stem}.jsx"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(react_code)

    print(f"Generated {output_file}")