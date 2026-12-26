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
            # Azure routes requests by deployment name.
            model=os.environ.get("AZURE_OPENAI_DEPLOYMENT") or "gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": "Explain the CAP theorem in distributed systems in simple terms.",
                },
            ],
        )
        # A filtered completion can have no printable text.
        content = response.choices[0].message.content if response.choices else None
        if not content or not content.strip():
            sys.exit("Error: No text returned. Check the model and content filters.")
        print(content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
