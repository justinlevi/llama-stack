# Llama Stack Server Management

This document describes how to start and stop the Llama Stack server using `uv`.

## Prerequisites

- [uv](https://docs.astral.sh/uv/) - Python package manager
- [Ollama](https://ollama.com/download) - Local LLM runtime
- A Llama model pulled in Ollama (e.g., `ollama pull qwen3:latest`)

## Starting the Server

### Method 1: Build and Run (Recommended for first time)

This command builds the Llama Stack distribution and starts the server automatically:

```bash
OLLAMA_URL=http://localhost:11434 \
  uv run --with llama-stack llama stack build --distro starter --image-type venv --run
```

This will:
- Create a virtual environment named `llama-stack-env`
- Install the `llama-stack` package
- Build the starter distribution configuration
- Start the server on port 8321
- Keep the server running in the foreground

### Method 2: Run existing configuration

If you've already built the distribution, you can run it directly:

```bash
source llama-stack-env/bin/activate
export OLLAMA_URL=http://localhost:11434
llama stack run ~/.llama/distributions/starter/starter-run.yaml --port 8321
```

## Checking Server Status

Check if the server is running:

```bash
# Check for running processes
ps aux | grep "llama_stack.core.server" | grep -v grep

# Test the API endpoint
curl http://localhost:8321/v1/openai/v1/models
```

## Stopping the Server

To stop the Llama Stack server:

```bash
# Find and kill the server process
pkill -f "llama_stack.core.server"

# Or if you need to force kill
pkill -9 -f "llama_stack.core.server"
```

## Testing the Server

Once running, you can test with curl:

```bash
# Test with Ollama model
curl -X POST http://localhost:8321/v1/openai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer none" \
  -d '{
    "model": "ollama/qwen3:latest",
    "messages": [
      {"role": "user", "content": "Hello, how are you?"}
    ]
  }'
```

## Using the Python Client

Example Python scripts in this directory:
- `demo_script.py` - RAG demo with vector database
- `example_qwen_chat.py` - Interactive chat with Qwen model
- `test_qwen.py` - Simple test script

Run them with:

```bash
# Using uv (no activation needed)
uv run --with llama-stack-client example_qwen_chat.py

# Or with activated venv
source llama-stack-env/bin/activate
python example_qwen_chat.py
```

## Configuration

The server configuration is stored at:
```
~/.llama/distributions/starter/starter-run.yaml
```

This file configures:
- Available model providers (Ollama, OpenAI, Anthropic, etc.)
- API endpoints and keys
- Database paths
- Server port (default: 8321)

## Troubleshooting

### Server won't start
- Check if port 8321 is already in use: `lsof -i :8321`
- Ensure Ollama is running: `ollama list`
- Check logs for errors in the terminal where you started the server

### Can't connect to server
- Verify server is running: `ps aux | grep llama_stack`
- Check the endpoint: `curl http://localhost:8321/`
- Ensure you're using the correct model prefix (e.g., `ollama/` for Ollama models)

### Models not available
- Ensure models are pulled in Ollama: `ollama list`
- Check environment variables are set (especially `OLLAMA_URL`)
- Verify the model name in your code matches exactly (e.g., `ollama/qwen3:latest`)

## Available Model Providers

The server acts as a unified gateway to multiple LLM providers:
- **Ollama** (local): Prefix models with `ollama/`
- **OpenAI**: Prefix with `openai/`
- **Anthropic**: Prefix with `anthropic/`
- **Google Gemini**: Prefix with `gemini/`
- **Fireworks**: Prefix with `fireworks/`
- **Together AI**: Prefix with `together/`
- **Groq**: Prefix with `groq/`
- And many more...

Set API keys as environment variables before starting the server:
```bash
export OPENAI_API_KEY=your_key
export ANTHROPIC_API_KEY=your_key
# etc...
```