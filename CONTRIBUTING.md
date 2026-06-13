# Contributing

Keep skills concise and portable.

- Do not hardcode personal absolute paths.
- Prefer `CODEX_CHAT_LOG_ROOT` for archive location overrides.
- Keep `SKILL.md` focused on instructions Codex needs at runtime.
- Put deterministic behavior in scripts under `skills/conversation-logger/scripts`.
- Validate skills before opening a pull request.

Validation command:

`quick_validate.py` is provided by the upstream Codex skills tooling; replace `/path/to/` with the actual clone location.

```bash
python3 /path/to/quick_validate.py skills/conversation-logger
python3 /path/to/quick_validate.py skills/chat-log
```
