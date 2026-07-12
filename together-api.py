import os
import sys

from openai import OpenAI


def main():
    api_key = os.environ.get("TOGETHER_API_KEY")
    if not api_key:
        sys.exit("Error: TOGETHER_API_KEY environment variable not set")

    try:
        client = OpenAI(api_key=api_key, base_url="https://api.together.xyz/v1")
        response = client.chat.completions.create(
            model="meta-llama/Llama-3-70b-chat-hf",
            messages=[
                {
                    "role": "user",
                    "content": "Explain how transformers work in 5 bullet points.",
                },
            ],
        )
        print(response.choices[0].message.content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
