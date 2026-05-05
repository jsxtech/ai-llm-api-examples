import replicate
import os
import sys


def main():
    api_token = os.environ.get("REPLICATE_API_TOKEN")
    if not api_token:
        sys.exit("Error: REPLICATE_API_TOKEN environment variable not set")

    try:
        output = replicate.run(
            "meta/meta-llama-3-70b-instruct",
            input={"prompt": "Write a one-paragraph explanation of how neural networks learn."},
        )
        print("".join(output))
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
