import os
import subprocess
from bs4 import BeautifulSoup

from logger import setup_logger

logger = setup_logger()

OUTPUT_DIR = "output"


class SyntaxErrorDetected(Exception):
    pass


# ---------- HTML ----------

def check_html(path: str):
    logger.info("Checking HTML syntax")

    try:
        with open(path, "r", encoding="utf-8") as f:
            soup = BeautifulSoup(f, "html.parser")
    except Exception as e:
        raise SyntaxErrorDetected(f"HTML parse failed: {e}")

    if soup.html is None:
        raise SyntaxErrorDetected("Missing <html> tag")

    if soup.head is None:
        raise SyntaxErrorDetected("Missing <head> tag")

    if soup.body is None:
        raise SyntaxErrorDetected("Missing <body> tag")

    logger.info("HTML syntax OK")


# ---------- CSS ----------

def check_css(path: str):
    logger.info("Checking CSS syntax")

    try:
        with open(path, "r", encoding="utf-8") as f:
            css = f.read()
    except Exception as e:
        raise SyntaxErrorDetected(f"CSS read failed: {e}")

    if css.count("{") != css.count("}"):
        raise SyntaxErrorDetected("CSS braces are unbalanced")

    if css.count("(") != css.count(")"):
        raise SyntaxErrorDetected("CSS parentheses are unbalanced")

    logger.info("CSS syntax OK")


# ---------- JavaScript ----------

def check_js(path: str):
    logger.info("Checking JavaScript syntax")

    try:
        result = subprocess.run(
            ["node", "--check", path],
            capture_output=True,
            text=True
        )
    except FileNotFoundError:
        raise SyntaxErrorDetected("Node.js not found. JS syntax check unavailable.")

    if result.returncode != 0:
        raise SyntaxErrorDetected(f"JavaScript syntax error:\n{result.stderr}")

    logger.info("JavaScript syntax OK")


# ---------- Orchestrator ----------

def run_syntax_checks(output_dir: str = OUTPUT_DIR):
    logger.info("Running syntax validation layer")

    html = os.path.join(output_dir, "index.html")
    css = os.path.join(output_dir, "style.css")
    js = os.path.join(output_dir, "script.js")

    for file in (html, css, js):
        if not os.path.exists(file):
            raise SyntaxErrorDetected(f"Missing file: {file}")

    check_html(html)
    check_css(css)
    check_js(js)

    logger.info("All syntax checks passed successfully")


if __name__ == "__main__":
    try:
        run_syntax_checks()
    except SyntaxErrorDetected as e:
        logger.error(f"SYNTAX CHECK FAILED: {e}")
        raise
