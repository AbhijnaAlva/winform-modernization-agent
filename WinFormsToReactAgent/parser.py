from pathlib import Path

def find_designer_files(root_folder):
    return list(Path(root_folder).rglob("*.Designer.cs"))

def read_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()