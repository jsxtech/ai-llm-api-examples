import os
import sys

from openai import OpenAI


def main():
    api_key = os.environ.get("PERPLEXITY_API_KEY")
    if not api_key:
        sys.exit("Error: PERPLEXITY_API_KEY environment variable not set")

    try:
        client = OpenAI(api_key=api_key, base_url="https://api.perplexity.ai")
        response = client.chat.completions.create(
            model="sonar-pro",
            messages=[
                {
                    "role": "user",
                    "content": "What are the latest trends in AI infrastructure in 2025?",
                },
            ],
        )
        print(response.choices[0].message.content)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
