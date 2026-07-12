import os
import sys

import cohere


def main():
    api_key = os.environ.get("COHERE_API_KEY")
    if not api_key:
        sys.exit("Error: COHERE_API_KEY environment variable not set")

    try:
        client = cohere.ClientV2(api_key=api_key)
        response = client.chat(
            model="command-r-plus",
            messages=[
                {
                    "role": "user",
                    "content": "Summarize the pros and cons of microservices architecture in bullet points.",
                },
            ],
        )
        print(response.message.content[0].text)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
