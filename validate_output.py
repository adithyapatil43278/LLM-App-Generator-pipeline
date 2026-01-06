import json

ALLOWED_FILES = {"index.html", "style.css", "script.js"}

class ValidationError(Exception):
    pass

from logger import setup_logger
logger = setup_logger()

def validate_llm_output(raw_text: str) -> dict:
    logger.info("Validating LLM output")
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as e:
        raise ValidationError(f"Invalid JSON: {e}")

    if "files" not in data:
        raise ValidationError("Missing 'files' key")

    files = data["files"]

    if not isinstance(files, dict):
        raise ValidationError("'files' must be an object")

    if set(files.keys()) != ALLOWED_FILES:
        raise ValidationError(
            f"'files' must contain exactly {ALLOWED_FILES}, got {set(files.keys())}"
        )

    for name, content in files.items():
        if not isinstance(content, str):
            raise ValidationError(f"'{name}' must be a string")
        if not content.strip():
            raise ValidationError(f"'{name}' is empty")

    logger.info("LLM output validated successfully")

    return data


if __name__ == "__main__":
    with open("llm_output.txt", "r", encoding="utf-8") as f:
        raw = f.read()

    validate_llm_output(raw)
    print("LLM output is valid.")
