import cohere
import os
import sys


def main():
    api_key = os.environ.get("COHERE_API_KEY")
    if not api_key:
        sys.exit("Error: COHERE_API_KEY environment variable not set")

    try:
        client = cohere.Client(api_key=api_key)
        response = client.chat(
            model="command-r-plus",
            message="Summarize the pros and cons of microservices architecture in bullet points.",
        )
        print(response.text)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
