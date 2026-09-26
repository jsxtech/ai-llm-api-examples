import os
import sys

import boto3


def main():
    try:
        # No API key needed — boto3 uses the AWS credential chain:
        # env vars (AWS_ACCESS_KEY_ID) → ~/.aws/credentials → IAM role
        region = os.environ.get("AWS_REGION", "us-east-1")
        client = boto3.client("bedrock-runtime", region_name=region)
        response = client.converse(
            modelId="anthropic.claude-3-haiku-20240307-v1:0",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"text": "What are 3 best practices for writing clean Python code?"}
                    ],
                },
            ],
            inferenceConfig={"maxTokens": 1024},
        )
        print(response["output"]["message"]["content"][0]["text"])
    except Exception as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
