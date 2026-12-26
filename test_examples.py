import os
import runpy
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

PROVIDERS = "azure-openai cerebras deepseek fireworks openai perplexity sambanova together".split()


class ExampleTests(unittest.TestCase):
    def test_completions(self):
        for provider in PROVIDERS:
            sdk = MagicMock()
            client = sdk.AzureOpenAI if provider == "azure-openai" else sdk.OpenAI
            create = client.return_value.chat.completions.create
            env = {
                provider.upper().replace("-", "_") + "_API_KEY": "test",
                "AZURE_OPENAI_ENDPOINT": "https://example.org",
            }
            with patch.dict(sys.modules, openai=sdk), patch.dict(os.environ, env, clear=True):
                main = runpy.run_path(f"{provider}-api.py")["main"]
                for text in (None, "", "  ", "answer"):
                    with (
                        self.subTest(provider=provider, text=text),
                        patch("builtins.print") as output,
                    ):
                        message = SimpleNamespace(content=text)
                        create.return_value.choices = [SimpleNamespace(message=message)]
                        if text == "answer":
                            main()
                            output.assert_called_once_with(text)
                        else:
                            with self.assertRaisesRegex(SystemExit, "No text"):
                                main()
                            output.assert_not_called()
                if provider == "azure-openai":
                    self.assertEqual(create.call_args.kwargs["model"], "gpt-4o-mini")
                    os.environ["AZURE_OPENAI_DEPLOYMENT"] = "custom"
                create.return_value.choices = []
                with self.assertRaisesRegex(SystemExit, "No text"):
                    main()
                if provider == "azure-openai":
                    self.assertEqual(create.call_args.kwargs["model"], "custom")

    def test_ollama(self):
        with patch("requests.post") as post, patch("builtins.print") as output:
            main = runpy.run_path("ollama-api.py")["main"]
            for payload in ([], {}, {"message": None}, {"message": {"content": " "}}):
                post.return_value.json.return_value = payload
                with self.assertRaisesRegex(SystemExit, "no message text"):
                    main()
            output.assert_not_called()
            post.return_value.json.return_value = {"message": {"content": "answer"}}
            main()
            output.assert_called_once_with("answer")
