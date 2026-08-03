import re

def extract_controls(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    controls = []

    # Find all Button declarations
    button_pattern = r"this\.(\w+)\.Text = \"([^\"]+)\";"

    for match in re.finditer(button_pattern, content):
        controls.append({
            "type": "Button",
            "name": match.group(1),
            "text": match.group(2)
        })

    # Find Labels
    label_pattern = r"this\.(label\d+)\.Text = \"([^\"]+)\";"

    for match in re.finditer(label_pattern, content):
        controls.append({
            "type": "Label",
            "name": match.group(1),
            "text": match.group(2)
        })

    return controls