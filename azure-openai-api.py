import os
import sys

from openai import AzureOpenAI


def main():
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
    api_key = os.environ.get("AZURE_OPENAI_API_KEY")
    if not endpoint or not api_key:
        sys.exit(
            "Error: AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY environment variables must be set"
        )

    try:
        client = AzureOpenAI(azure_endpoint=endpoint, api_key=api_key, api_version="2024-02-01")
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": "Explain the CAP theorem in distributed systems in simple terms.",
                },
            ],
        )
        print(response.choices[0].message.content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
