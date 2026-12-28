# Multi LLM Demo

A small Python command-line demo that sends one prompt to four AI providers and prints the answer:

- OpenAI
- Anthropic
- Google Gemini
- Groq

You choose one provider at start. The program sends your prompt to that provider only.

## Requirements

- Python 3.9 or newer
- API keys for the providers you want to use

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows (Git Bash)
   source .venv/Scripts/activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file from the example:

   ```bash
   cp .env.example .env
   ```

5. Put your real keys in `.env`:

   ```env
   OPENAI_API_KEY=...
   ANTHROPIC_API_KEY=...
   GEMINI_API_KEY=...
   GROQ_API_KEY=...
   ```

   You need only the keys for the providers you plan to use.

## Run

```bash
python llm_demo.py
```

The program asks for a provider number and a prompt:

```
==============================
MULTI LLM DEMO
==============================

Choose Provider
1. OpenAI
2. Anthropic
3. Gemini
4. Groq

Enter choice: 1

Ask something: Why is the sky blue?
```

Then it prints the answer from the selected provider.

## Project files

| File | Purpose |
| --- | --- |
| `llm_demo.py` | Main program: clients, provider functions, and the CLI menu. |
| `requirements.txt` | Python package list. |
| `.env.example` | Template for the API key variables. |

## Models used

| Provider | Model |
| --- | --- |
| OpenAI | `gpt-5-mini` |
| Anthropic | `claude-sonnet-4-6` |
| Gemini | `gemini-4-carbon` |
| Groq | `openai/gpt-oss-20b` |

To use another model, change the `model` value in the matching function in `llm_demo.py`.

## Security note

Do not commit your `.env` file. It holds your private API keys. Keep it local, or add it to `.gitignore`.

## License

No license is set for this project.
