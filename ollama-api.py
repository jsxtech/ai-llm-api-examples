import sys

import requests


def main():
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3",
                "messages": [
                    {
                        "role": "user",
                        "content": "What is the difference between a stack and a queue?",
                    }
                ],
                "stream": False,
            },
            timeout=60,
        )
        response.raise_for_status()
        payload = response.json()
        message = payload.get("message") if isinstance(payload, dict) else None
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, str) or not content.strip():
            sys.exit("Error: Ollama returned no message text.")
        print(content)
    except requests.RequestException as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
