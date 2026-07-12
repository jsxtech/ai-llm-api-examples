import os
import sys

from groq import Groq


def main():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        sys.exit("Error: GROQ_API_KEY environment variable not set")

    try:
        client = Groq(api_key=api_key)
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": "Write a fast python script to sort a list of dictionaries by a specific key.",
                },
            ],
            model="llama3-8b-8192",
        )
        print(chat_completion.choices[0].message.content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
