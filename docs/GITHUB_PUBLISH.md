# Publish to GitHub

## Recommended repository name

| Name | Why |
|------|-----|
| **`langgraph-observability-agent`** (recommended) | Clear for search: LangGraph + observability + agent |
| **`llm-observability-agent`** | Matches this folder name if you prefer consistency |

Use **lowercase** and **hyphens** (GitHub convention).

---

## Steps

### 1. Pre-push safety

```bash
cd /path/to/llm-observability-agent
git status
# Must NOT list .env — if it appears, run: git reset HEAD .env  (and ensure .gitignore has .env)
./scripts/check-before-github-push.sh 2>/dev/null || true
```

### 2. Create the repo on GitHub

1. Open **https://github.com/new**
2. **Repository name:** `langgraph-observability-agent` (or your choice)
3. **Public** (or Private)
4. **Do not** add README, .gitignore, or license (you already have them)
5. Click **Create repository**

### 3. Add remote and push

Replace **`YOUR_USER`** with your GitHub username (e.g. `Niranjan-tiwari`):

```bash
git remote add origin git@github.com:YOUR_USER/langgraph-observability-agent.git
git branch -M main
git push -u origin main
```

If `origin` already exists with a wrong URL:

```bash
git remote set-url origin git@github.com:YOUR_USER/langgraph-observability-agent.git
git push -u origin main
```

**HTTPS + PAT** (if you don’t use SSH):

```bash
git remote add origin https://github.com/YOUR_USER/langgraph-observability-agent.git
git push -u origin main
```

### 4. GitHub “About” box

Repo → **⚙ Settings** → **General** (or click **⚙** next to About on the main page).

Copy description + topics from **[`.github/ABOUT-github-ui.md`](../.github/ABOUT-github-ui.md)**.

### 5. If push fails

| Error | What to do |
|--------|------------|
| `Repository not found` | Create the empty repo on GitHub first (same name as in URL). |
| `Permission denied (publickey)` | Add SSH key: https://github.com/settings/keys |
| Push protection / secret scan | Remove any real API keys or webhook URLs from files; use `.env` only locally. |

---

## After publish

- Add a **short README** badge or “Used with Ollama” note if you want.
- Optional: **GitHub Actions** later for lint/tests (no secrets in workflow files).
