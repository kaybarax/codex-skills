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

## Validation Workflow

Before opening a PR, smoke-test all skills and helper scripts:

```bash
# Syntax-check all Python scripts
python3 -m py_compile skills/conversation-logger/scripts/*.py

# Syntax-check the install script
bash -n scripts/install.sh

# Verify argument parsing
python3 skills/conversation-logger/scripts/log_turn.py --help
python3 skills/conversation-logger/scripts/find_logs.py --help

# Dry-run the install script
CODEX_HOME=/tmp/codex-test-home bash scripts/install.sh

# Confirm scripts are executable
ls -l skills/conversation-logger/scripts/*.py
```

Then run an end-to-end smoke test of the logging pipeline:

```bash
CODEX_CHAT_LOG_ROOT=/tmp/codex-smoke-test \
printf 'smoke test content\n' | \
  python3 skills/conversation-logger/scripts/log_turn.py \
  --role user \
  --title 'PR smoke test' \
  --slug pr-smoke-test
```

Verify the command exits 0. Before declaring the installation valid in CI or a local sandbox, ensure `CODEX_HOME` is set in the environment.

## Notes

Codex skills are trigger-based, not guaranteed global background hooks. Start a chat with `$chat-log` when you want logging enabled for that conversation.
