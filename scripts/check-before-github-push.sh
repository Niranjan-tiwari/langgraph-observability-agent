#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo "== Pre-push check =="
if git ls-files --error-unmatch .env &>/dev/null; then
  echo "ERROR: .env is tracked — unstage and add to .gitignore."
  exit 1
fi
if command -v rg &>/dev/null; then
  if rg -l 'sk-[a-zA-Z0-9]{20,}|hooks\.slack\.com/services/[A-Za-z0-9/]+|ghp_[A-Za-z0-9]{20,}' \
      --glob '!check-before-github-push.sh' . 2>/dev/null | head -5 | grep -q .; then
    echo "ERROR: Possible secrets in repo — fix before push."
    exit 1
  fi
fi
echo "OK"
exit 0
