import os
import sys

import requests

API_URL = "https://router.huggingface.co/hf-inference/models/facebook/bart-large-mnli"


def classify_text(text, headers):
    payload = {
        "inputs": text,
        "parameters": {"candidate_labels": ["bug report", "feature request", "billing issue"]},
    }
    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


def main():
    hf_token = os.environ.get("HF_TOKEN")
    if not hf_token:
        sys.exit("Error: HF_TOKEN environment variable not set")

    headers = {"Authorization": f"Bearer {hf_token}"}

    try:
        output = classify_text("I was overcharged on my last invoice, please fix this.", headers)
        print(output)
    except requests.RequestException as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
