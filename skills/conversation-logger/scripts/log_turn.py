#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path


DEFAULT_ROOT = Path(os.environ.get("CODEX_CHAT_LOG_ROOT", "~/workspace/codex-workspace")).expanduser()


def slugify(value: str, fallback: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    slug = re.sub(r"-{2,}", "-", slug)
    return (slug or fallback)[:80].strip("-") or fallback


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    parent = path.parent
    counter = 2
    while True:
        candidate = parent / f"{stem}-{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def read_content(content_file: str | None) -> str:
    if content_file:
        return Path(content_file).read_text(encoding="utf-8")
    return sys.stdin.read()


def yaml_escape(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def main() -> int:
    parser = argparse.ArgumentParser(description="Log a Codex conversation turn as Markdown.")
    parser.add_argument("--root", default=str(DEFAULT_ROOT), help="Archive root directory.")
    parser.add_argument("--thread-dir", help="Existing thread directory to append to.")
    parser.add_argument("--slug", help="Slug for a new thread directory.")
    parser.add_argument("--role", required=True, choices=["user", "assistant", "system", "tool"])
    parser.add_argument("--title", default="", help="Short title for the turn.")
    parser.add_argument("--content-file", help="File containing Markdown body. Defaults to stdin.")
    args = parser.parse_args()

    now = dt.datetime.now().astimezone()
    stamp = now.strftime("%Y-%m-%d-%H%M%S")
    root = Path(args.root).expanduser()
    root.mkdir(parents=True, exist_ok=True)

    if args.thread_dir:
        thread_dir = Path(args.thread_dir).expanduser()
        thread_dir.mkdir(parents=True, exist_ok=True)
    else:
        thread_slug = slugify(args.slug or args.title or "codex-thread", "codex-thread")
        thread_dir = unique_path(root / f"{stamp}-{thread_slug}")
        thread_dir.mkdir(parents=True, exist_ok=False)

    title = args.title.strip() or args.role
    file_slug = slugify(title, args.role)
    file_path = unique_path(thread_dir / f"{stamp}-{args.role}-{file_slug}.md")
    content = read_content(args.content_file).rstrip() + "\n"

    markdown = (
        "---\n"
        f"role: {yaml_escape(args.role)}\n"
        f"created_at: {yaml_escape(now.isoformat())}\n"
        f"thread: {yaml_escape(thread_dir.name)}\n"
        f"title: {yaml_escape(title)}\n"
        "---\n\n"
        f"# {title}\n\n"
        f"{content}"
    )
    file_path.write_text(markdown, encoding="utf-8")

    print(json.dumps({"thread_dir": str(thread_dir), "file_path": str(file_path)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
