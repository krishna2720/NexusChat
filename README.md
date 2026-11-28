# NexusChat AI Assistant

NexusChat is a small command-line AI assistant built with Python. It uses an OpenAI-compatible chat completion API and can answer questions or call local Python tools for tasks such as getting the current date and time or checking live weather.

The default setup works with Ollama, which exposes a local OpenAI-compatible API.

## Features

- Interactive terminal chat
- OpenAI-compatible model providers
- Chained function/tool calling
- Current date and time tool
- Live city weather lookup through `wttr.in`
- Configurable debug logging
- Streaming response test scripts
- Environment-based configuration through a `.env` file

## Project Structure

```text
.
|-- simple_ai_assistance.py  # Main interactive chat application
|-- tools.py                 # Tool definitions and tool execution logic
|-- stream_test.py           # Basic streaming chat example
|-- stream_tools_test.py     # Streaming tool-call parsing example
|-- utilities/
|   `-- utilities.py         # Debug logging helper
|-- .env                     # Local configuration; must not be committed
`-- .gitignore
```

## Requirements

- Windows 10/11
- Python 3.10 or newer
- Ollama, or another OpenAI-compatible API server
- Internet access for weather requests

Python packages used by the project:

- `openai`
- `python-dotenv`
- `requests`

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/krishna2720/NexusChat.git
cd NexusChat
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks the activation script, allow it for the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install openai python-dotenv requests
```

### 4. Install and start Ollama

Install Ollama, then download a model that supports tool/function calling. For example:

```powershell
ollama pull qwen3:4b
ollama serve
```

Ollama's OpenAI-compatible API normally runs at `http://127.0.0.1:11434/v1`.

## Environment Configuration

Create a `.env` file in the project root:

```env
BASE_URL=http://127.0.0.1:11434/v1
API_KEY=ollama
MODEL=qwen3:4b
DEBUG=True
```

| Variable | Description |
| --- | --- |
| `BASE_URL` | OpenAI-compatible API base URL |
| `API_KEY` | API key required by the provider |
| `MODEL` | Model name exposed by the provider |
| `DEBUG` | Set to `True` to show tool and step logs |

For Ollama, `API_KEY` can be any non-empty placeholder because Ollama does not require a real API key.

Never commit `.env`, API keys, private endpoints, or provider credentials. The repository `.gitignore` excludes `.env`, virtual environments, bytecode caches, and VS Code settings.

## Run the Assistant

Start Ollama and then run:

```powershell
python simple_ai_assistance.py
```

Example session:

```text
Krishna: What is the current time?
Assistant: The current date and time is 2026-11-28 15:45:50

Krishna: What is the weather in Pune?
Assistant: Pune: ...

Krishna: exit
```

The assistant accepts `exit`, `quit`, `bye`, or `goodbye` to close the session.

The application allows up to five tool-call steps in a single user request. If that limit is reached, it returns:

```text
sorry, i could not finish the task within the step limit
```

## Available Tools

| Tool | Arguments | Description |
| --- | --- | --- |
| `get_current_time` | None | Returns the local system date and time |
| `get_city_weather` | `city` | Returns current weather text for a city |
| `get_user_city` | None | Returns the configured user city (`Bangalore`) |

The weather data is fetched from `https://wttr.in/<city>?format=3`.

## Streaming Examples

Run a basic streaming completion:

```powershell
python stream_test.py
```

Run the streaming tool-call parser example:

```powershell
python stream_tools_test.py
```

These scripts are useful for testing provider streaming behavior and function-call parsing before running the main assistant.

## Troubleshooting

### `Connection refused`

Make sure Ollama is running:

```powershell
ollama serve
```

Confirm that `BASE_URL` points to `/v1`, not the Ollama homepage URL.

### Model not found

Pull the model configured in `.env`:

```powershell
ollama pull qwen3:4b
```

If you use another model, update `MODEL` accordingly.

### Tool calls are not working

- Use a model that supports function/tool calling.
- Keep `BASE_URL` pointed to an OpenAI-compatible endpoint.
- Set `DEBUG=True` to inspect tool names, arguments, and results.
- Confirm `requests` and `python-dotenv` are installed in the active virtual environment.

### Weather request fails

Check the internet connection and verify that `https://wttr.in` is reachable. `requests` has a 10-second timeout for weather calls.

## Security and Privacy

- Chat messages are sent to the configured model provider.
- Tool execution runs locally in Python.
- `get_user_city` is currently fixed to `Bangalore`; it does not read the operating system location.
- Do not enter passwords, tokens, personal secrets, or sensitive documents into chat prompts.
- Keep `.env` out of source control and use provider-specific credentials in real deployments.

## Contributing

Contributions are welcome. Keep changes small and focused:

1. Create a feature branch.
2. Make the implementation change.
3. Test the main assistant and affected tool calls.
4. Open a pull request with setup and behavior details.
