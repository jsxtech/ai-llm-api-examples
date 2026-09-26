import os
import sys

import replicate


def main():
    api_token = os.environ.get("REPLICATE_API_TOKEN")
    if not api_token:
        sys.exit("Error: REPLICATE_API_TOKEN environment variable not set")

    try:
        client = replicate.Client(api_token=api_token)
        output = client.run(
            "meta/meta-llama-3-70b-instruct",
            input={"prompt": "Write a one-paragraph explanation of how neural networks learn."},
        )
        print("".join(str(chunk) for chunk in output))
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
