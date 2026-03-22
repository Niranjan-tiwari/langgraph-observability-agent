# LLM Observability Agent (LangGraph)

A small **LangGraph** demo for **log-style signals → LLM triage**: fetch (mock) logs → **summarize** → **root cause** → **suggested fix** → optional **Slack** notification.

| Mode | Behavior |
|------|----------|
| **OpenAI** | Used when `OPENAI_API_KEY` is set (default model `gpt-4o-mini`). |
| **Ollama** | Used when no OpenAI key — local LLM at `OLLAMA_BASE_URL` / `OLLAMA_MODEL` (default `codellama:latest`). |
| **Fallback** | If the primary LLM call fails, retries with **Ollama**. |

---

## Security (nothing secret in git)

- **No API keys, tokens, or Slack webhooks are committed.** They belong only in **`.env`** (local).
- **`.env` is listed in `.gitignore`** — verify before every push: `git status` must not show `.env`.
- **`.env.example`** only shows variable *names* and safe defaults (localhost Ollama). Copy it to `.env` on your machine; never push `.env`.
- Optional check: `./scripts/check-before-github-push.sh`

---

## Prerequisites

- **Python 3.10+**
- For local LLM: [Ollama](https://ollama.com) running and a chat model installed (`ollama list`). Examples: `codellama:latest`, `qwen2.5-coder:1.5b`. Set **`OLLAMA_MODEL`** in `.env` to match.

---

## Setup

**Option A — standard venv**

```bash
cd llm-observability-agent
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # optional; add keys/webhook only locally
```

**Option B — [uv](https://docs.astral.sh/uv/)** (if `python3 -m venv` is unavailable)

```bash
cd llm-observability-agent
uv venv .venv && source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env
```

**One-shot:** `./setup_and_run.sh` (requires `uv`).

---

## Run

```bash
source .venv/bin/activate
python agent.py
# or: python main.py
```

- **Slack:** set `SLACK_WEBHOOK_URL` in `.env` and `SLACK_SEND=1` to POST. Otherwise the final message is **printed only** (safe default).

---

## Environment variables

| Variable | Meaning |
|----------|---------|
| `OPENAI_API_KEY` | If set, uses OpenAI first |
| `OPENAI_MODEL` | Default `gpt-4o-mini` |
| `OLLAMA_BASE_URL` | Default `http://127.0.0.1:11434` |
| `OLLAMA_MODEL` | Default `codellama:latest` |
| `SLACK_WEBHOOK_URL` | Slack Incoming Webhook (local only) |
| `SLACK_SEND` | `1` / `true` to POST to Slack |

---

## Repository layout

| Path | Purpose |
|------|---------|
| `agent.py` | LangGraph nodes + `build_graph()` |
| `main.py` | CLI entry → `agent.main()` |
| `requirements.txt` | Dependencies |
| `setup_and_run.sh` | uv venv + install + run |
| `docs/GITHUB_PUBLISH.md` | How to push to GitHub |
| `scripts/check-before-github-push.sh` | Quick secret hygiene check |
| `.github/ABOUT-github-ui.md` | Copy-paste **Description** + **Topics** for GitHub |

---

## Publish to GitHub

Suggested repo name: **`langgraph-observability-agent`** (or **`llm-observability-agent`**).

Full steps: [`docs/GITHUB_PUBLISH.md`](docs/GITHUB_PUBLISH.md) · About box text: [`.github/ABOUT-github-ui.md`](.github/ABOUT-github-ui.md)

---

## License

[MIT](LICENSE)
