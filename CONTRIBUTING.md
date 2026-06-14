# Contributing

Keep skills concise and portable.

- Do not hardcode personal absolute paths.
- Prefer `CODEX_CHAT_LOG_ROOT` for archive location overrides.
- Keep `SKILL.md` focused on instructions Codex needs at runtime.
- Put deterministic behavior in scripts under `skills/conversation-logger/scripts`.
- Validate skills before opening a pull request.

> **Note:** `/path/to/quick_validate.py` is a placeholder — replace it with the actual path to `quick_validate.py` in your local checkout (available under `skills/skill-creator/scripts/`).

Validation commands:

```bash
python3 /path/to/quick_validate.py skills/conversation-logger
python3 /path/to/quick_validate.py skills/chat-log
```
