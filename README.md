# LLM Observability Agent (LangGraph)

Small **LangGraph** pipeline: mock log fetch → **analyze** → **root cause** → **suggested action** → optional **Slack**.

- **OpenAI** if `OPENAI_API_KEY` is set (default model `gpt-4o-mini`).
- Otherwise **Ollama** at `OLLAMA_BASE_URL` with `OLLAMA_MODEL` (default `codellama:latest`).
- If the primary LLM errors, it **falls back to Ollama**.

## Prerequisites

- Python **3.10+**
- For local LLM: [Ollama](https://ollama.com) running and at least one chat model, e.g.  
  `ollama pull codellama` or `ollama pull llama3`  
  Set **`OLLAMA_MODEL`** in `.env` to match `ollama list` (e.g. `codellama:latest`, `qwen2.5-coder:1.5b`).

## Setup

```bash
cd llm-observability-agent
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # optional; edit if using OpenAI or Slack
```

## Run

```bash
source .venv/bin/activate
python agent.py
```

- **Slack:** put your webhook in `.env` as `SLACK_WEBHOOK_URL` and set `SLACK_SEND=1` to actually POST. By default it only **prints** the message (safe for local dev).

## Env vars

| Variable | Meaning |
|----------|---------|
| `OPENAI_API_KEY` | If set, uses OpenAI first |
| `OPENAI_MODEL` | Default `gpt-4o-mini` |
| `OLLAMA_BASE_URL` | Default `http://127.0.0.1:11434` |
| `OLLAMA_MODEL` | Default `codellama:latest` |
| `SLACK_WEBHOOK_URL` | Incoming webhook URL |
| `SLACK_SEND` | `1` / `true` to POST to Slack |

## Publish to GitHub

**Suggested repo name:** `langgraph-observability-agent` (or `llm-observability-agent` to match this folder).

Step-by-step: [`docs/GITHUB_PUBLISH.md`](docs/GITHUB_PUBLISH.md) · About text: [`.github/ABOUT-github-ui.md`](.github/ABOUT-github-ui.md)

Do **not** commit `.env` (it’s gitignored).

## Layout

- `agent.py` — graph + nodes
- `requirements.txt` — dependencies
