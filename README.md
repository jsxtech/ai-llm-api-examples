# AI Provider API Examples

A collection of Python scripts demonstrating how to call various AI provider APIs.

## Providers

| Script | Provider | Model | Env Var |
|--------|----------|-------|---------|
| `openai-api.py` | OpenAI | gpt-4o-mini | `OPENAI_API_KEY` |
| `anthropic-api.py` | Anthropic | claude-sonnet-4-20250514 | `ANTHROPIC_API_KEY` |
| `gemini-api.py` | Google Gemini | gemini-1.5-flash | `GEMINI_API_KEY` |
| `groq-api.py` | Groq | llama3-8b-8192 | `GROQ_API_KEY` |
| `mistral-api.py` | Mistral | mistral-large-latest | `MISTRAL_API_KEY` |
| `cohere-api.py` | Cohere | command-r-plus | `COHERE_API_KEY` |
| `huggingface-api.py` | Hugging Face | bart-large-mnli | `HF_TOKEN` |
| `perplexity-api.py` | Perplexity | sonar-pro | `PERPLEXITY_API_KEY` |
| `together-api.py` | Together AI | Llama-3-70b-chat-hf | `TOGETHER_API_KEY` |
| `deepseek-api.py` | DeepSeek | deepseek-chat | `DEEPSEEK_API_KEY` |
| `fireworks-api.py` | Fireworks AI | llama-v3p1-70b-instruct | `FIREWORKS_API_KEY` |
| `bedrock-api.py` | AWS Bedrock | claude-3-haiku | AWS credentials |
| `azure-openai-api.py` | Azure OpenAI | gpt-4o-mini | `AZURE_OPENAI_ENDPOINT` + `AZURE_OPENAI_API_KEY` |
| `replicate-api.py` | Replicate | meta-llama-3-70b-instruct | `REPLICATE_API_TOKEN` |
| `ollama-api.py` | Ollama (local) | llama3 | None (local server) |
| `sambanova-api.py` | SambaNova | Meta-Llama-3.1-405B-Instruct | `SAMBANOVA_API_KEY` |
| `ai21-api.py` | AI21 Labs | jamba-mini | `AI21_API_KEY` |
| `voyage-api.py` | Voyage AI | voyage-2 (embeddings) | `VOYAGE_API_KEY` |
| `cerebras-api.py` | Cerebras | llama3.1-70b | `CEREBRAS_API_KEY` |

## Provider Details

### OpenAI (`openai-api.py`)
The most widely used LLM API. GPT-4o-mini offers a good balance of quality and cost. Supports chat completions, function calling, vision, and embeddings. Uses the official `openai` Python SDK.
- Docs: https://platform.openai.com/docs
- Pricing: Pay-per-token, varies by model

### Anthropic (`anthropic-api.py`)
Creator of Claude models known for strong reasoning, safety, and long context windows (up to 200K tokens). Uses the `anthropic` SDK with a messages-based API.
- Docs: https://docs.anthropic.com
- Pricing: Pay-per-token, input/output priced separately

### Google Gemini (`gemini-api.py`)
Google's multimodal AI models. Gemini 1.5 Flash is optimized for speed and cost efficiency with a 1M token context window. Uses the `google-generativeai` SDK.
- Docs: https://ai.google.dev/docs
- Pricing: Free tier available, then pay-per-token

### Groq (`groq-api.py`)
Ultra-fast inference platform using custom LPU hardware. Runs open-source models (Llama, Mixtral) at extremely low latency. OpenAI-compatible SDK.
- Docs: https://console.groq.com/docs
- Pricing: Free tier available, very competitive per-token pricing

### Mistral (`mistral-api.py`)
French AI company offering efficient open-weight and proprietary models. Mistral Large is their flagship for complex reasoning. Uses the `mistralai` SDK.
- Docs: https://docs.mistral.ai
- Pricing: Pay-per-token, open models also available for self-hosting

### Cohere (`cohere-api.py`)
Enterprise-focused AI with strong RAG (retrieval-augmented generation) capabilities. Command R+ excels at grounded generation with citations. Uses the `cohere` SDK.
- Docs: https://docs.cohere.com
- Pricing: Pay-per-token, enterprise plans available

### Hugging Face (`huggingface-api.py`)
The largest open-source ML model hub. Inference API provides access to thousands of models for various tasks (classification, generation, embeddings). Uses REST API directly.
- Docs: https://huggingface.co/docs/api-inference
- Pricing: Free tier for most models, Pro for higher rate limits

### Perplexity (`perplexity-api.py`)
AI-powered search engine that provides answers with real-time web citations. Sonar Pro combines LLM reasoning with live internet search. OpenAI-compatible API.
- Docs: https://docs.perplexity.ai
- Pricing: Pay-per-request, includes search costs

### Together AI (`together-api.py`)
Inference platform for open-source models with competitive pricing. Hosts Llama, Mixtral, and many other models. OpenAI-compatible API.
- Docs: https://docs.together.ai
- Pricing: Pay-per-token, varies by model size

### DeepSeek (`deepseek-api.py`)
Chinese AI lab known for strong coding and reasoning models at very low cost. DeepSeek-Chat is their general-purpose model. OpenAI-compatible API.
- Docs: https://platform.deepseek.com/api-docs
- Pricing: Extremely competitive per-token pricing

### Fireworks AI (`fireworks-api.py`)
High-performance inference platform optimized for speed. Hosts open-source models with fast cold-start times and high throughput. OpenAI-compatible API.
- Docs: https://docs.fireworks.ai
- Pricing: Pay-per-token, volume discounts available

### AWS Bedrock (`bedrock-api.py`)
AWS's managed AI service providing access to models from Anthropic, Meta, Mistral, and others. No API keys needed — uses IAM authentication. Uses `boto3` SDK.
- Docs: https://docs.aws.amazon.com/bedrock
- Pricing: Pay-per-token, on-demand or provisioned throughput

### Azure OpenAI (`azure-openai-api.py`)
Microsoft's enterprise deployment of OpenAI models with Azure security, compliance, and regional availability. Same models as OpenAI but with enterprise features. Uses `openai` SDK with Azure configuration.
- Docs: https://learn.microsoft.com/azure/ai-services/openai
- Pricing: Pay-per-token, same rates as OpenAI

### Replicate (`replicate-api.py`)
Platform for running open-source models via a simple API. Supports image generation, LLMs, audio, and video models. Pay only for compute time. Uses the `replicate` SDK.
- Docs: https://replicate.com/docs
- Pricing: Pay-per-second of compute

### Ollama (`ollama-api.py`)
Run LLMs locally on your own hardware. Supports Llama, Mistral, Phi, Gemma, and many others. No API key needed — completely free and private. Uses local REST API.
- Docs: https://ollama.com
- Pricing: Free (runs on your hardware)

### SambaNova (`sambanova-api.py`)
AI hardware company offering cloud inference on custom RDU chips. Known for fast inference on very large models (405B parameters). OpenAI-compatible API.
- Docs: https://community.sambanova.ai/docs
- Pricing: Free tier available, enterprise plans

### AI21 Labs (`ai21-api.py`)
Israeli AI company behind the Jamba model family (SSM-Transformer hybrid architecture). Jamba models offer efficient long-context processing. Uses the `ai21` SDK.
- Docs: https://docs.ai21.com
- Pricing: Pay-per-token

### Voyage AI (`voyage-api.py`)
Specialized in high-quality text embeddings for search and RAG. Voyage-2 produces embeddings optimized for retrieval accuracy. Uses the `voyageai` SDK.
- Docs: https://docs.voyageai.com
- Pricing: Pay-per-token (embedding input)

### Cerebras (`cerebras-api.py`)
AI hardware company with wafer-scale chips enabling extremely fast inference. Offers the fastest token generation speeds available. OpenAI-compatible API.
- Docs: https://docs.cerebras.ai
- Pricing: Pay-per-token, competitive rates

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
export OPENAI_API_KEY="your-key"
python openai-api.py
```

For Azure OpenAI, set `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY`.
Set `AZURE_OPENAI_DEPLOYMENT` to your deployment name if it differs from `gpt-4o-mini`.

The OpenAI SDK examples and Ollama exit with an error if the reply contains no text.

For Ollama, run `ollama serve` in one terminal. In another terminal, download the model and run the example:

```bash
ollama pull llama3
python ollama-api.py
```

For AWS Bedrock, configure AWS credentials via `aws configure` or environment variables.
