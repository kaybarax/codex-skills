#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
codex_home="${CODEX_HOME:-$HOME/.codex}"
skills_dir="$codex_home/skills"
echo "CODEX_HOME: $codex_home"
echo "Skills directory: $skills_dir"

mkdir -p "$skills_dir"
rm -rf "$skills_dir/conversation-logger" "$skills_dir/chat-log"
cp -R "$repo_root/skills/conversation-logger" "$skills_dir/conversation-logger"
cp -R "$repo_root/skills/chat-log" "$skills_dir/chat-log"
chmod +x "$skills_dir/conversation-logger/scripts/log_turn.py"
chmod +x "$skills_dir/conversation-logger/scripts/find_logs.py"

cat <<EOF
Installed Codex chat logging skills:
  $skills_dir/conversation-logger
  $skills_dir/chat-log

Use in a new Codex chat:
  \$chat-log Help me with this project.

Default archive root:
  ~/workspace/codex-workspace

Optional override:
  export CODEX_CHAT_LOG_ROOT=/path/to/your/codex-workspace
EOF
