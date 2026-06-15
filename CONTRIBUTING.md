# Contributing

Keep skills concise and portable.

- Do not hardcode personal absolute paths in examples or code.
- Use `CODEX_CHAT_LOG_ROOT` instead of hardcoded paths for the archive location.
- Keep `SKILL.md` focused on instructions Codex needs at runtime.
- Put deterministic behavior in scripts under `skills/conversation-logger/scripts`.
- Validate skills before opening a pull request.

Validation command:

```bash
python3 /path/to/quick_validate.py skills/conversation-logger
python3 /path/to/quick_validate.py skills/chat-log
```
