import os
import sys

import voyageai


def main():
    api_key = os.environ.get("VOYAGE_API_KEY")
    if not api_key:
        sys.exit("Error: VOYAGE_API_KEY environment variable not set")

    try:
        client = voyageai.Client(api_key=api_key)
        result = client.embed(
            ["Python is a programming language", "JavaScript runs in the browser"],
            model="voyage-2",
        )
        for i, embedding in enumerate(result.embeddings):
            print(f"Text {i + 1}: {len(embedding)} dimensions")
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
