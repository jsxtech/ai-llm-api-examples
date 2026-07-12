import os
import sys

import google.generativeai as genai


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("Error: GEMINI_API_KEY environment variable not set")

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(
            "Explain the difference between compiled and interpreted languages with examples of each.",
        )
        print(response.text)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
