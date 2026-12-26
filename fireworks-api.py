import os
import sys

from openai import OpenAI


def main():
    api_key = os.environ.get("FIREWORKS_API_KEY")
    if not api_key:
        sys.exit("Error: FIREWORKS_API_KEY environment variable not set")

    try:
        client = OpenAI(api_key=api_key, base_url="https://api.fireworks.ai/inference/v1")
        response = client.chat.completions.create(
            model="accounts/fireworks/models/llama-v3p1-70b-instruct",
            messages=[
                {
                    "role": "user",
                    "content": "Compare REST and GraphQL APIs in a concise table format.",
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
