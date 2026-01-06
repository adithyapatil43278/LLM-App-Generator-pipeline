import os
from validate_output import validate_llm_output
from logger import setup_logger
logger = setup_logger()

def extract_files(validated_json: dict, output_dir="output"):
    logger.info(f"Writing files to {output_dir}/")
    os.makedirs(output_dir, exist_ok=True)

    for filename, content in validated_json["files"].items():
        path = os.path.join(output_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)


if __name__ == "__main__":
    with open("llm_output.txt", "r", encoding="utf-8") as f:
        raw = f.read()

    validated = validate_llm_output(raw)
    extract_files(validated)

    print("Files written to ./output/")
