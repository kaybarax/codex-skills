#!/usr/bin/env bash
set -euo pipefail

# Usage: install.sh [--dry-run]
dry_run=false

case "${1:-}" in
    --dry-run) dry_run=true ;;
    "")
        # no arguments — normal install
        ;;
    --help|-h)
        echo "Usage: $0 [--dry-run]"
        exit 0
        ;;
    *)
        echo "Usage: $0 [--dry-run]" >&2
        exit 1
        ;;
esac

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
codex_home="${CODEX_HOME:-$HOME/.codex}"
skills_dir="$codex_home/skills"

if $dry_run; then
    echo "[DRY-RUN] mkdir -p $skills_dir"
    echo "[DRY-RUN] rm -rf $skills_dir/conversation-logger $skills_dir/chat-log"
    echo "[DRY-RUN] cp -R $repo_root/skills/conversation-logger $skills_dir/conversation-logger"
    echo "[DRY-RUN] cp -R $repo_root/skills/chat-log $skills_dir/chat-log"
    echo "[DRY-RUN] chmod +x $skills_dir/conversation-logger/scripts/log_turn.py"
    echo "[DRY-RUN] chmod +x $skills_dir/conversation-logger/scripts/find_logs.py"
    echo "[DRY-RUN] Would install Codex chat logging skills:"
    echo "[DRY-RUN]   $skills_dir/conversation-logger"
    echo "[DRY-RUN]   $skills_dir/chat-log"
else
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
fi
