#!/bin/sh
#
# validate.sh — Validate codex-skills structure and permissions.
#
# Checks:
#   1. Expected skill directories exist
#   2. SKILL.md files exist in each skill directory
#   3. conversation-logger helper scripts are executable
#
# Exits 0 if all checks pass, non-zero otherwise.
#

set -u

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
errors=0

printf '=== Validating codex-skills ===\n\n'

# ---------------------------------------------------------------------------
# 1. Check skill directories exist
# ---------------------------------------------------------------------------
for dir in 'skills/chat-log' 'skills/conversation-logger'; do
    if [ -d "${repo_root}/${dir}" ]; then
        printf '  [PASS] %s exists\n' "${dir}"
    else
        printf '  [FAIL] %s does not exist\n' "${dir}"
        errors=$((errors + 1))
    fi
done

printf '\n'

# ---------------------------------------------------------------------------
# 2. Check SKILL.md files exist
# ---------------------------------------------------------------------------
for skill in 'skills/chat-log' 'skills/conversation-logger'; do
    file="${skill}/SKILL.md"
    if [ -f "${repo_root}/${file}" ]; then
        printf '  [PASS] %s found\n' "${file}"
    else
        printf '  [FAIL] %s not found\n' "${file}"
        errors=$((errors + 1))
    fi
done

printf '\n'

# ---------------------------------------------------------------------------
# 3. Check conversation-logger scripts are executable
# ---------------------------------------------------------------------------
for script in 'find_logs.py' 'log_turn.py'; do
    path="skills/conversation-logger/scripts/${script}"
    if [ -x "${repo_root}/${path}" ]; then
        printf '  [PASS] %s is executable\n' "${path}"
    else
        printf '  [FAIL] %s is not executable\n' "${path}"
        errors=$((errors + 1))
    fi
done

printf '\n'

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
if [ "${errors}" -eq 0 ]; then
    printf '  All checks passed.\n'
else
    printf '  %d check(s) failed.\n' "${errors}"
fi

exit "${errors}"
