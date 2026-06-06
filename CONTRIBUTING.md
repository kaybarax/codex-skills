# Contributing

Use this checklist when adding a new skill or updating an existing one.
Tick each item before submitting.

## ❏ 1. SKILL.md metadata

Every skill needs a `SKILL.md` in its directory.
- [ ] YAML frontmatter with `name` (kebab-case slug) and `description` (one-line trigger phrase).
- [ ] Body contains workflow instructions the AI agent will follow at runtime.
- [ ] Keep instructions concise — tell the agent _what_ to do, not how to install.
- [ ] Reference examples: `skills/conversation-logger/SKILL.md` (implementation),
      `skills/chat-log/SKILL.md` (alias that delegates to another skill).

## ❏ 2. Executable helper scripts

Only needed if your skill has deterministic behavior to encapsulate.
- [ ] Place scripts under `skills/<skill-name>/scripts/`.
- [ ] Make them executable via `chmod +x` (handled by `scripts/install.sh`).
- [ ] Accept stdin as an alternative to `--content-file` / `--file` args when natural.
- [ ] No hardcoded absolute paths — use relative paths or env vars (e.g. `CODEX_CHAT_LOG_ROOT`).
- [ ] Reference examples: `skills/conversation-logger/scripts/log_turn.py`,
      `skills/conversation-logger/scripts/find_logs.py`.

## ❏ 3. agents/ config

Optionally register the skill in the agent's interface.
- [ ] Create `skills/<skill-name>/agents/openai.yaml` with
      `interface.display_name`, `interface.short_description`, and `interface.default_prompt`.
- [ ] Simple alias skills (no scripts) may only need this file + SKILL.md.
- [ ] Reference example: `skills/chat-log/agents/openai.yaml`.

## ❏ 4. Avoiding local / private paths

- [ ] Never hardcode personal absolute paths in SKILL.md, scripts, or README.
- [ ] Use env vars (e.g. `CODEX_CHAT_LOG_ROOT`) for filesystem location overrides.
- [ ] Reference other skills or scripts at runtime via `~/.codex/skills/<name>/...`.

## ❏ 5. Install expectations

- [ ] If the new skill needs special handling (copy, chmod), update `scripts/install.sh`.
- [ ] Run `./scripts/install.sh` to verify installation works before submitting.

## ❏ 6. Validation before submitting

- [ ] Run `./scripts/install.sh` smoke test in a clean checkout.
- [ ] Manually verify: SKILL.md renders correctly, scripts are executable, no broken references.
- [ ] If adding scripts, do a quick inline `python3` invocation to confirm they import and parse args.
