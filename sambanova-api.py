import os
import sys

from openai import OpenAI


def main():
    api_key = os.environ.get("SAMBANOVA_API_KEY")
    if not api_key:
        sys.exit("Error: SAMBANOVA_API_KEY environment variable not set")

    try:
        client = OpenAI(api_key=api_key, base_url="https://api.sambanova.ai/v1")
        response = client.chat.completions.create(
            model="Meta-Llama-3.1-405B-Instruct",
            messages=[{"role": "user", "content": "What is the difference between TCP and UDP?"}],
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
