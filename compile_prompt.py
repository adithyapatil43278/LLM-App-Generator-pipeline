import json
from logger import setup_logger
logger = setup_logger()

def compile_prompt(input_json: dict) -> str:
    logger.info("Compiling prompt")############

    task = input_json["task"]
    brief = input_json["brief"]
    checks = input_json.get("checks", [])

    checks_text = "\n".join(f"- {c}" for c in checks)

    prompt = f"""
You are generating a STATIC web application.

TASK ID:
{task}

BRIEF:
{brief}

REQUIREMENTS:
- Use ONLY HTML, CSS, and vanilla JavaScript
- Do NOT use external libraries or frameworks
- Do NOT fetch external APIs
- The app must satisfy the following checks:
{checks_text}

OUTPUT FORMAT (MANDATORY):
Return ONLY valid JSON in the exact structure below.
Do NOT include explanations, markdown, or extra text.

{{
  "files": {{
    "index.html": "<complete HTML file>",
    "style.css": "<complete CSS file>",
    "script.js": "<complete JavaScript file>"
  }}
}}

Any deviation from this format is invalid.
""".strip()

    return prompt


if __name__ == "__main__":
    with open("input.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    print(compile_prompt(data))
