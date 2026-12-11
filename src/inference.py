import os
import requests

API_URL = os.getenv(
    "VLLM_API_URL",
    "http://127.0.0.1:18000/v1"
)

MODEL_NAME = "customer-support-lora"

SYSTEM_PROMPT = (
    "You are a helpful e-commerce customer support assistant."
)


def generate_response(question):
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ],
        "temperature": 0,
        "repetition_penalty": 1.0,
        "max_tokens": 512
    }

    response = requests.post(
        f"{API_URL}/chat/completions",
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    while True:
        question = input("\nCustomer: ")

        if question.lower() == "exit":
            break

        print("\nAssistant:", generate_response(question))
