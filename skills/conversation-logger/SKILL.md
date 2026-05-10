---
name: conversation-logger
description: Create, maintain, search, and reuse per-conversation Markdown archives for Codex work. Use when the user asks to log, journal, archive, record, mirror, persist, find, search, summarize, reference, continue from, or bring in context from Codex conversation threads; when starting or continuing a Codex workspace conversation log; or when saving user and assistant turns as separate timestamped Markdown files.
---

# Conversation Logger

## Overview

Create a timestamped folder for each Codex conversation or work thread, save each user query and assistant response as its own Markdown file, and retrieve prior chat context when needed. The default archive root is `~/workspace/codex-workspace`; set `CODEX_CHAT_LOG_ROOT` to override it.

## Logging Workflow

1. At the beginning of a conversation or work thread, create or select a thread folder:
   - Prefer a concise slug from the user's request, such as `create-conversation-logger-skill`.
   - Use the helper script to create the folder and write the first user query.
   - Keep the returned `thread_dir` path in mind for the rest of the conversation.
2. For every user query in that same thread, write one Markdown file with role `user`.
3. Before sending each substantive assistant response, write the response text to one Markdown file with role `assistant`.
4. If a response is a short progress update, log it only when it contains meaningful state, decisions, or outcomes. Always log final answers.
5. Never overwrite an existing log file. The helper script appends a numeric suffix if a timestamp collision occurs.

## Helper Script

Use `scripts/log_turn.py` from this skill directory:

```bash
python3 ~/.codex/skills/conversation-logger/scripts/log_turn.py \
  --role user \
  --title "Create conversation logger skill" \
  --slug create-conversation-logger-skill \
  --content-file /tmp/current-user-query.md
```

The script prints JSON containing `thread_dir` and `file_path`. Reuse `thread_dir` for subsequent turns:

```bash
python3 ~/.codex/skills/conversation-logger/scripts/log_turn.py \
  --thread-dir ~/workspace/codex-workspace/2026-05-10-174500-create-conversation-logger-skill \
  --role assistant \
  --title "Implementation complete" \
  --content-file /tmp/current-assistant-response.md
```

The script also accepts content on stdin when `--content-file` is omitted.

## Retrieval Workflow

When the user asks to find, reference, continue from, or summarize another chat:

1. Use `scripts/find_logs.py recent` to inspect recent thread folders if the target thread is unclear.
2. Use `scripts/find_logs.py search "<query>"` for keyword lookup across all Markdown logs.
3. Use `scripts/find_logs.py show "<thread-substring>"` to inspect one thread's turn list.
4. Use `scripts/find_logs.py context "<thread-substring>"` to produce compact Markdown context for Codex to read into the current chat.
5. Cite or link the specific Markdown files that informed the answer when useful.
6. If logging is active for the current chat, log the user's retrieval request and the assistant response as normal.

Common commands:

```bash
python3 ~/.codex/skills/conversation-logger/scripts/find_logs.py recent
python3 ~/.codex/skills/conversation-logger/scripts/find_logs.py search "Vercel deployment"
python3 ~/.codex/skills/conversation-logger/scripts/find_logs.py show "conversation-logger"
python3 ~/.codex/skills/conversation-logger/scripts/find_logs.py context "conversation-logger"
```

Prefer `context` when the user wants to continue from a prior chat. Prefer `search` when they remember only a topic, phrase, or problem.

## Naming Rules

- Thread folder format: `YYYY-MM-DD-HHMMSS-slug`
- Turn file format: `YYYY-MM-DD-HHMMSS-role-title.md`
- Use lowercase slugs with hyphens.
- Keep titles short and descriptive.
- Add YAML frontmatter to every Markdown file with `role`, `created_at`, `thread`, and `title`.

## Practical Notes

- If the thread was not logged from the first turn, create the folder as soon as this skill is invoked and log the current user request.
- For a shorter explicit trigger, the user may invoke the alias skill with `$chat-log`.
- If the user asks for logging to be "always on," explain that Codex skills are triggered by session context rather than a guaranteed global hook, then follow this workflow whenever the skill is active.
- Do not include secrets, credentials, API keys, private tokens, or full sensitive file contents in logs unless the user explicitly asks and it is necessary.
- When summarizing a very long assistant response, prefer logging the exact final answer. For intermediate tool output, log concise summaries unless the user asked to preserve raw output.
- When retrieving prior logs, avoid dumping entire long threads into the response. Summarize what matters, then provide file paths for traceability.
