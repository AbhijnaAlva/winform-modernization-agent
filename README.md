# WinForm Modernization Agent

An AI-powered modernization agent that converts legacy .NET WinForms UI into modern React components.

## Overview

Legacy WinForms applications are difficult to modernize manually. This project demonstrates an AI-assisted migration workflow that analyzes WinForms Designer files (`*.Designer.cs`) and automatically generates equivalent React UI components.

This project is built as a Proof of Concept (PoC) for modernizing legacy desktop applications into web applications using Large Language Models (LLMs).

---

## Architecture

```
                Legacy WinForms Project
                         │
                         ▼
              Discover Designer Files
                         │
                         ▼
               Parse WinForms Controls
                         │
                         ▼
                Build AI Prompt
                         │
                         ▼
                  Gemini AI Model
                         │
                         ▼
              Generate React Component
                         │
                         ▼
                 React Output Folder
```

---

## Current Features

- Discover WinForms Designer files automatically
- Parse legacy `.Designer.cs` files
- AI-powered React component generation
- Material UI based React components
- Modular architecture
- Easy to extend for additional controls

---

## Project Structure

```
winform-modernization-agent/

│
├── main.py
├── parser.py
├── ui_extractor.py
├── prompt_builder.py
├── react_generator.py
├── requirements.txt
├── .env
├── output/
└── README.md
```

---

## Technology Stack

- Python 3.11
- Google Gemini API
- React
- Material UI
- Regular Expressions
- dotenv

---

## How It Works

### Step 1

The agent scans the legacy WinForms project and discovers all `.Designer.cs` files.

### Step 2

Each Designer file is read and parsed.

### Step 3

A structured AI prompt is generated describing the legacy UI.

### Step 4

Gemini converts the WinForms UI into a React component.

### Step 5

The generated React component is written into the `output` folder.

---

## Example Workflow

```
Form1.Designer.cs

        │

        ▼

Python Parser

        │

        ▼

Gemini AI

        │

        ▼

Form1.jsx
```

---

## Future Improvements

- Structured UI JSON generation
- Layout extraction (Position, Size, Parent hierarchy)
- Event handler migration
- Automatic React routing generation
- TypeScript support
- Tailwind CSS support
- Multi-Agent architecture using LangGraph
- Visual validation against original WinForms screens

---

## Example Use Cases

- Legacy WinForms modernization
- Desktop to Web migration
- UI modernization
- AI-assisted code migration
- Enterprise application modernization

---

## Limitations

This project is currently a Proof of Concept.

Current implementation focuses on UI generation only.

Future versions will include:

- Business logic migration
- Event handler conversion
- Model-to-TypeScript conversion
- API integration generation

---

## Running the Project

Clone the repository

```bash
git clone https://github.com/<your-username>/winform-modernization-agent.git
```

Navigate into the project

```bash
cd winform-modernization-agent
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GEMINI_API_KEY=YOUR_API_KEY
```

Run

```bash
python main.py
```

---

## Roadmap

- [x] Discover WinForms Designer files
- [x] Parse legacy UI
- [x] Generate AI prompts
- [x] Generate React components
- [ ] Generate complete React project
- [ ] Convert event handlers
- [ ] Multi-agent orchestration
- [ ] Visual comparison and validation

---

## Author

Built as an AI-assisted modernization Proof of Concept demonstrating how legacy WinForms applications can be transformed into React-based web applications using Large Language Models.