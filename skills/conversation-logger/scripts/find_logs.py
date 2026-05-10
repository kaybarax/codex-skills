#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path


DEFAULT_ROOT = Path(os.environ.get("CODEX_CHAT_LOG_ROOT", "~/workspace/codex-workspace")).expanduser()


def iter_threads(root: Path) -> list[Path]:
    if not root.exists():
        return []
    return sorted(
        [path for path in root.iterdir() if path.is_dir() and not path.name.startswith(".")],
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )


def iter_markdown(thread_dir: Path) -> list[Path]:
    return sorted(thread_dir.glob("*.md"))


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data, body


def compact_body(body: str, limit: int) -> str:
    body = re.sub(r"\s+", " ", body).strip()
    if len(body) <= limit:
        return body
    return body[: max(0, limit - 3)].rstrip() + "..."


def thread_summary(thread_dir: Path, preview_chars: int) -> dict[str, object]:
    files = iter_markdown(thread_dir)
    turns = []
    for path in files:
        meta, body = parse_frontmatter(read_text(path))
        turns.append(
            {
                "file": str(path),
                "role": meta.get("role", ""),
                "created_at": meta.get("created_at", ""),
                "title": meta.get("title", path.stem),
                "preview": compact_body(body, preview_chars),
            }
        )
    return {
        "thread": thread_dir.name,
        "path": str(thread_dir),
        "turn_count": len(files),
        "modified_at": thread_dir.stat().st_mtime,
        "turns": turns,
    }


def find_thread(root: Path, selector: str) -> Path:
    candidate = Path(selector).expanduser()
    if candidate.exists() and candidate.is_dir():
        return candidate
    matches = [thread for thread in iter_threads(root) if selector.lower() in thread.name.lower()]
    if not matches:
        raise SystemExit(f"No thread matched: {selector}")
    return matches[0]


def command_recent(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    rows = []
    for thread in iter_threads(root)[: args.limit]:
        files = iter_markdown(thread)
        rows.append(
            {
                "thread": thread.name,
                "path": str(thread),
                "turn_count": len(files),
                "latest_file": str(files[-1]) if files else "",
            }
        )
    print(json.dumps(rows, indent=2))
    return 0


def command_search(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    pattern = re.compile(re.escape(args.query), 0 if args.case_sensitive else re.IGNORECASE)
    results = []
    for thread in iter_threads(root):
        for path in iter_markdown(thread):
            text = read_text(path)
            match = pattern.search(text)
            if not match:
                continue
            start = max(0, match.start() - args.context)
            end = min(len(text), match.end() + args.context)
            results.append(
                {
                    "thread": thread.name,
                    "file": str(path),
                    "match": compact_body(text[start:end], args.preview_chars),
                }
            )
            if len(results) >= args.limit:
                print(json.dumps(results, indent=2))
                return 0
    print(json.dumps(results, indent=2))
    return 0


def command_show(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    thread = find_thread(root, args.thread)
    print(json.dumps(thread_summary(thread, args.preview_chars), indent=2))
    return 0


def command_context(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    thread = find_thread(root, args.thread)
    summary = thread_summary(thread, args.preview_chars)
    print(f"# Prior Chat Context: {summary['thread']}\n")
    print(f"Path: `{summary['path']}`")
    print(f"Turns: {summary['turn_count']}\n")
    for turn in summary["turns"]:
        print(f"## {turn['role'] or 'turn'}: {turn['title']}")
        print(f"File: `{turn['file']}`")
        if turn["created_at"]:
            print(f"Created: `{turn['created_at']}`")
        print()
        print(turn["preview"])
        print()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Find and summarize Codex conversation logs.")
    parser.add_argument("--root", default=str(DEFAULT_ROOT), help="Conversation archive root.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    recent = subparsers.add_parser("recent", help="List recent conversation threads.")
    recent.add_argument("--limit", type=int, default=10)
    recent.set_defaults(func=command_recent)

    search = subparsers.add_parser("search", help="Search all Markdown logs for text.")
    search.add_argument("query")
    search.add_argument("--limit", type=int, default=20)
    search.add_argument("--context", type=int, default=120)
    search.add_argument("--preview-chars", type=int, default=300)
    search.add_argument("--case-sensitive", action="store_true")
    search.set_defaults(func=command_search)

    show = subparsers.add_parser("show", help="Show turn previews for one thread.")
    show.add_argument("thread", help="Thread folder path or substring of the thread name.")
    show.add_argument("--preview-chars", type=int, default=500)
    show.set_defaults(func=command_show)

    context = subparsers.add_parser("context", help="Print Markdown context for one prior thread.")
    context.add_argument("thread", help="Thread folder path or substring of the thread name.")
    context.add_argument("--preview-chars", type=int, default=1200)
    context.set_defaults(func=command_context)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
