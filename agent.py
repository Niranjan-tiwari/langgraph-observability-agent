#!/usr/bin/env python3
"""
LLM Observability Agent (LangGraph)
OpenAI + local Ollama fallback; optional Slack notification.
"""
from __future__ import annotations

import os
from typing import List, TypedDict

import requests
from dotenv import load_dotenv
from langgraph.graph import END, StateGraph

load_dotenv()

# -------------------------------
# CONFIG
# -------------------------------
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "").strip()
SLACK_SEND = os.getenv("SLACK_SEND", "").lower() in ("1", "true", "yes")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
# Default matches common local installs; override in .env (e.g. qwen2.5-coder:1.5b)
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "codellama:latest")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

USE_OPENAI = bool(os.getenv("OPENAI_API_KEY"))

# -------------------------------
# LLM SETUP (AUTO SWITCH)
# -------------------------------
llm = None
if USE_OPENAI:
    print("✅ Using OpenAI LLM")
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)
else:
    print("⚡ Using local LLM (Ollama)")
    from langchain_ollama import ChatOllama

    llm = ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0,
        base_url=OLLAMA_BASE_URL,
    )


def safe_llm_call(prompt: str):
    try:
        return llm.invoke(prompt)
    except Exception as e:
        print(f"⚠️ Primary LLM failed ({e!s}); trying Ollama fallback...")
        from langchain_ollama import ChatOllama

        local_llm = ChatOllama(
            model=OLLAMA_MODEL,
            temperature=0,
            base_url=OLLAMA_BASE_URL,
        )
        return local_llm.invoke(prompt)


# -------------------------------
# STATE (partial updates from nodes)
# -------------------------------
class State(TypedDict, total=False):
    alert: str
    logs: List[str]
    analysis: str
    root_cause: str
    action: str


# -------------------------------
# NODE 1: FETCH LOGS
# -------------------------------
def fetch_logs(state: State):
    print("🔍 Fetching logs...")

    # Replace with Elasticsearch / Loki query later
    logs = [
        "ERROR: Redis timeout at 10:32",
        "ERROR: DB connection refused",
        "WARN: High latency in service A",
        "ERROR: Redis timeout at 10:33",
    ]

    return {"logs": logs}


# -------------------------------
# NODE 2: ANALYZE LOGS
# -------------------------------
def analyze_logs(state: State):
    print("🧠 Analyzing logs...")

    logs_text = "\n".join(state.get("logs") or [])

    prompt = f"""Analyze the following logs and summarize the issue clearly:

Logs:
{logs_text}
"""

    response = safe_llm_call(prompt)
    content = response.content if hasattr(response, "content") else str(response)
    return {"analysis": content}


# -------------------------------
# NODE 3: ROOT CAUSE
# -------------------------------
def find_root_cause(state: State):
    print("🔎 Finding root cause...")

    prompt = f"""Based on the analysis below, identify the most likely root cause:

Analysis:
{state.get('analysis', '')}
"""

    response = safe_llm_call(prompt)
    content = response.content if hasattr(response, "content") else str(response)
    return {"root_cause": content}


# -------------------------------
# NODE 4: ACTION
# -------------------------------
def suggest_action(state: State):
    print("🛠 Suggesting fix...")

    prompt = f"""Given the root cause below, suggest a concrete actionable fix:

Root Cause:
{state.get('root_cause', '')}
"""

    response = safe_llm_call(prompt)
    content = response.content if hasattr(response, "content") else str(response)
    return {"action": content}


# -------------------------------
# NODE 5: SLACK ALERT
# -------------------------------
def send_slack(state: State):
    print("📢 Slack step...")

    text = f"""🚨 ALERT: {state.get('alert', 'N/A')}

📊 Analysis:
{state.get('analysis', '')}

🔍 Root Cause:
{state.get('root_cause', '')}

🛠 Suggested Action:
{state.get('action', '')}
"""

    message = {"text": text}

    if SLACK_SEND and SLACK_WEBHOOK_URL:
        try:
            r = requests.post(
                SLACK_WEBHOOK_URL,
                json=message,
                timeout=15,
            )
            r.raise_for_status()
            print("✅ Posted to Slack")
        except Exception as e:
            print(f"⚠️ Slack POST failed: {e}")
    else:
        print("\n--- SLACK MESSAGE (not sent; set SLACK_WEBHOOK_URL + SLACK_SEND=1) ---")
        print(text)
        print("------------------------------------------------------------\n")

    return {}


# -------------------------------
# BUILD GRAPH
# -------------------------------
def build_graph():
    builder = StateGraph(State)

    builder.add_node("fetch_logs", fetch_logs)
    builder.add_node("analyze", analyze_logs)
    builder.add_node("root", find_root_cause)
    builder.add_node("action", suggest_action)
    builder.add_node("slack", send_slack)

    builder.set_entry_point("fetch_logs")

    builder.add_edge("fetch_logs", "analyze")
    builder.add_edge("analyze", "root")
    builder.add_edge("root", "action")
    builder.add_edge("action", "slack")
    builder.add_edge("slack", END)

    return builder.compile()


def main():
    graph = build_graph()

    input_data: State = {
        "alert": "High error rate detected in Service A",
    }

    result = graph.invoke(input_data)

    print("✅ FINAL STATE:")
    for k, v in result.items():
        if k == "logs" and isinstance(v, list):
            print(f"  {k}: {len(v)} lines")
        else:
            preview = (v[:200] + "…") if isinstance(v, str) and len(v) > 200 else v
            print(f"  {k}: {preview}")


if __name__ == "__main__":
    main()
