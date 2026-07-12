import os
import sys

from mistralai import Mistral


def main():
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        sys.exit("Error: MISTRAL_API_KEY environment variable not set")

    try:
        client = Mistral(api_key=api_key)
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=[
                {
                    "role": "user",
                    "content": "Write a Python function to find the longest common subsequence of two strings.",
                },
            ],
        )
        print(response.choices[0].message.content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
