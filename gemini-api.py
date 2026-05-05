import google.generativeai as genai
import os
import sys


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("Error: GEMINI_API_KEY environment variable not set")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = """
Extract all the technical requirements from the following messy meeting transcript.
Format the output as a JSON list.
[Insert Transcript]
"""

    try:
        response = model.generate_content(prompt)
        print(response.text)
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
