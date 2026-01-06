import os
import requests

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

MODEL = "meta-llama/llama-3-8b-instruct" #model

if not OPENROUTER_API_KEY:
    raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

from logger import setup_logger
logger = setup_logger()

def call_llm(prompt: str) -> str:
    logger.info("Calling LLM via OpenRouter")##############

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://example.com",
        "X-Title": "LLM App Generator Pipeline"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": "You are a strict code generator. Output ONLY valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.1,
        "max_tokens": 3000
    }

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload,
        timeout=90
    )

    print("STATUS:", response.status_code)

    if not response.headers.get("content-type", "").startswith("application/json"):
        raise RuntimeError(
            f"Non-JSON response from OpenRouter:\n{response.text[:1000]}"
        )

    response.raise_for_status()

    data = response.json()

    logger.info("LLM call successful")#############

    return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    from compile_prompt import compile_prompt
    import json

    with open("input.json", "r", encoding="utf-8") as f:
        input_data = json.load(f)

    prompt = compile_prompt(input_data)
    output = call_llm(prompt)

    with open("llm_output.txt", "w", encoding="utf-8") as f:
        f.write(output)

    print("LLM output written to llm_output.txt")
