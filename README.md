# Codex Skills

Shareable Codex skills for Markdown chat logging and cross-chat context lookup.

## Included Skills

- `chat-log`: short user-facing trigger. Start a chat with `$chat-log`.
- `conversation-logger`: implementation skill that writes, searches, and summarizes chat logs.

Together they let Codex create a timestamped folder per conversation and separate Markdown files for user and assistant turns. They also let later chats find and reuse prior chat context.

## Install

Clone this repo, then run:

```bash
./scripts/install.sh
```

By default, the installer copies skills into:

```text
~/.codex/skills
```

If your Codex home is somewhere else:

```bash
CODEX_HOME=/path/to/.codex ./scripts/install.sh
```

## Configure Log Location

The default archive root is:

```text
~/workspace/codex-workspace
```

To use a different location, set:

```bash
export CODEX_CHAT_LOG_ROOT=/path/to/codex-workspace
```

## Usage

Start logging a new chat:

```text
$chat-log Help me debug this repo.
```

Find prior logs:

```text
$chat-log find the logs about Vercel deployment
```

Continue from another chat:

```text
$chat-log continue from the conversation where we designed the logger skill
```

Summarize recent archived chats:

```text
$chat-log summarize my recent Codex chats
```

## Direct Helper Commands

```bash
~/.codex/skills/conversation-logger/scripts/find_logs.py recent
~/.codex/skills/conversation-logger/scripts/find_logs.py search "some topic"
~/.codex/skills/conversation-logger/scripts/find_logs.py show "thread substring"
~/.codex/skills/conversation-logger/scripts/find_logs.py context "thread substring"
```

Manual write smoke test:

```bash
printf 'hello from a manual user turn\n' | \
  ~/.codex/skills/conversation-logger/scripts/log_turn.py \
  --role user \
  --title 'Manual smoke test' \
  --slug manual-smoke-test
```

## Notes

Codex skills are trigger-based, not guaranteed global background hooks. Start a chat with `$chat-log` when you want logging enabled for that conversation.

## Troubleshooting

### Installation

- **Verify `CODEX_HOME`** — run `echo $CODEX_HOME`. If unset, the installer defaults to `$HOME/.codex`. Confirm this matches where your Codex config lives.
- **Confirm skills were installed** — check that `$CODEX_HOME/skills/conversation-logger/scripts/log_turn.py` exists (or the default path `~/.codex/skills/conversation-logger/scripts/log_turn.py`).
- **Skills not found** — the most common cause is `CODEX_HOME` pointing to the wrong directory. Run the installer again with the correct path: `CODEX_HOME=/path/to/.codex ./scripts/install.sh`.

### Logging Configuration

- **Verify `CODEX_CHAT_LOG_ROOT`** — run `echo $CODEX_CHAT_LOG_ROOT`. If unset, logs go to `~/workspace/codex-workspace` by default.
- **Check the directory exists** — run `ls -d "$CODEX_CHAT_LOG_ROOT"` (or `ls -d ~/workspace/codex-workspace` if the variable is not set). The directory is created automatically on first write, but verifying early catches misconfiguration.
- **Make it persistent** — add `export CODEX_CHAT_LOG_ROOT=/your/path` to your shell profile (`~/.bashrc`, `~/.zshrc`, or `~/.codexrc`) so the variable is set every time Codex runs.
- **Env var not picked up** — if Codex runs from a non-interactive shell, the variable must be set in a file that is always sourced (e.g., `~/.codexrc` or `~/.pam_environment`). A common gotcha is setting it only in an interactive shell config that is skipped by background or launchd processes.
