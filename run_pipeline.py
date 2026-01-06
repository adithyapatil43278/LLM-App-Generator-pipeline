import json
import sys

from logger import setup_logger
from compile_prompt import compile_prompt
from call_llm import call_llm
from validate_output import validate_llm_output
from extract_files import extract_files
from syntax_check import run_syntax_checks   # ← NEW

logger = setup_logger()


def run_pipeline(input_path: str):
    logger.info(f"Starting pipeline with input: {input_path}")

    # ---------- Step 1: Load input ----------
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            input_data = json.load(f)
        logger.info("Input JSON loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load input JSON: {e}")
        sys.exit(1)

    # ---------- Step 2: Compile prompt ----------
    try:
        prompt = compile_prompt(input_data)
        with open("compiled_prompt.txt", "w", encoding="utf-8") as f:
            f.write(prompt)
        logger.info("Prompt compiled and saved")
    except Exception as e:
        logger.error(f"Prompt compilation failed: {e}")
        sys.exit(1)

    # ---------- Step 3: Call LLM ----------
    try:
        llm_output = call_llm(prompt)
        with open("llm_output.txt", "w", encoding="utf-8") as f:
            f.write(llm_output)
        logger.info("LLM output received and saved")
    except Exception as e:
        logger.error(f"LLM call failed: {e}")
        sys.exit(1)

    # ---------- Step 4: Validate LLM output ----------
    try:
        validated = validate_llm_output(llm_output)
        logger.info("LLM output validated successfully")
    except Exception as e:
        logger.error(f"Validation failed: {e}")
        sys.exit(1)

    # ---------- Step 5: Extract files ----------
    try:
        extract_files(validated)
        logger.info("Files extracted to output directory")
    except Exception as e:
        logger.error(f"File extraction failed: {e}")
        sys.exit(1)

    # ---------- Step 6: Syntax check (NEW GATE) ----------
    try:
        run_syntax_checks()
        logger.info("Syntax checks passed")
    except Exception as e:
        logger.error(f"Syntax check failed: {e}")
        sys.exit(1)

    logger.info("Pipeline completed successfully 🎯")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python run_pipeline.py <input.json>")
        sys.exit(1)

    run_pipeline(sys.argv[1])
