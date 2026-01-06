# LLM App Generator Pipeline

A deterministic, auditable pipeline that generates static web applications
(HTML, CSS, JavaScript) using a Large Language Model (LLM), with strict
validation, syntax checking, and centralized logging.

This project treats the LLM as an untrusted component and enforces
machine-readable contracts at every stage.

---

## Features

- Structured prompt compilation from JSON input
- LLM-based code generation (OpenRouter backend)
- Strict output schema validation
- HTML, CSS, and JavaScript syntax checks
- Centralized logging to console and file
- Single-command pipeline execution

---

## Architecture Overview



input.json
↓
compile_prompt.py
↓
call_llm.py
↓
validate_output.py
↓
extract_files.py
↓
syntax_check.py


The pipeline fails fast if any stage produces invalid output.

---

## Requirements

- Python 3.10 or newer
- Node.js (required for JavaScript syntax validation)
- OpenRouter API key

Python dependencies:

```bash
pip install requests beautifulsoup4

Setup
1. Set OpenRouter API key

Linux / macOS:

export OPENROUTER_API_KEY="your_api_key_here"


Windows (PowerShell):

setx OPENROUTER_API_KEY "your_api_key_here"


Restart the terminal after setting the variable.

Usage

Prepare an input file (input.json) with the following structure:

{
  "task": "example-task",
  "brief": "Describe the web app to generate",
  "checks": [
    "Uses only HTML, CSS, and JavaScript",
    "Has a clean and minimal UI"
  ]
}


Run the pipeline:

python run_pipeline.py input.json


On success:

Generated files appear in the output/ directory

Execution details are logged to pipeline.log

Design Principles

LLM output is treated as untrusted input

Validation is strict and deterministic

Syntax checks prevent broken artifacts

Failures stop the pipeline immediately

Logging ensures observability and reproducibility

This project is intended for learning and experimentation, not production
deployment.