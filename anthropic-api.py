import os
import sys

import anthropic


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("Error: ANTHROPIC_API_KEY environment variable not set")

    try:
        client = anthropic.Anthropic(api_key=api_key)
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": "What are the top 5 design patterns every developer should know? Be concise.",
                },
            ],
        )
        print(message.content[0].text)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
