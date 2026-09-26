import os
import sys

from ai21 import AI21Client


def main():
    api_key = os.environ.get("AI21_API_KEY")
    if not api_key:
        sys.exit("Error: AI21_API_KEY environment variable not set")

    try:
        client = AI21Client(api_key=api_key)
        response = client.chat.completions.create(
            model="jamba-mini",
            messages=[
                {
                    "role": "user",
                    "content": "What are the SOLID principles in software engineering?",
                }
            ],
        )
        print(response.choices[0].message.content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
