#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


CODEX_HOME = Path.home() / ".codex"
SESSION_INDEX = CODEX_HOME / "session_index.jsonl"


def load_sessions() -> list[dict[str, Any]]:
    sessions: list[dict[str, Any]] = []
    if not SESSION_INDEX.exists():
        raise SystemExit(f"session index not found: {SESSION_INDEX}")

    with SESSION_INDEX.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            sessions.append(json.loads(line))

    if not sessions:
        raise SystemExit(f"no sessions found in {SESSION_INDEX}")

    return sessions


def pick_session(sessions: list[dict[str, Any]], session_id: str | None) -> dict[str, Any]:
    if session_id:
        for session in sessions:
            if session.get("id") == session_id:
                return session
        raise SystemExit(f"session id not found: {session_id}")

    return max(sessions, key=lambda item: item.get("updated_at", ""))


def find_rollout_filename(session_id: str) -> str | None:
    for root in (CODEX_HOME / "sessions", CODEX_HOME / "archived_sessions"):
        if not root.exists():
            continue
        matches = sorted(root.rglob(f"*{session_id}*.jsonl"))
        if matches:
            return matches[-1].name
    return None


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print Codex commit trailers for the latest or specified session."
    )
    parser.add_argument("--id", dest="session_id", help="Specific Codex session id to use.")
    parser.add_argument(
        "--include-rollout",
        action="store_true",
        help="Also print the matching rollout filename when available.",
    )
    args = parser.parse_args()

    session = pick_session(load_sessions(), args.session_id)
    print(f"Codex-Session: {session['id']}")
    print(f"Codex-Thread: {session.get('thread_name', '(unknown)')}")

    if args.include_rollout:
        rollout_name = find_rollout_filename(session["id"])
        if rollout_name:
            print(f"Codex-Rollout: {rollout_name}")


if __name__ == "__main__":
    main()
