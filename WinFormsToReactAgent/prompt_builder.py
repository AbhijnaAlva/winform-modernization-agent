def build_prompt(designer_code: str) -> str:
    return f"""
You are an expert .NET WinForms to React migration engineer.

Convert the following WinForms Designer.cs code into a React component.

Requirements:

- React 19
- Material UI
- Functional Component
- Preserve layout
- Use Box/Grid where appropriate
- Convert Buttons to MUI Button
- Convert TextBox to TextField
- Convert Labels to Typography
- Convert DataGridView to DataGrid/Table
- Return ONLY React code.
- Do not explain anything.

WinForms Code:

{designer_code}
"""