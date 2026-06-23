#!/usr/bin/env python3
"""Check whether a GitHub-backed skill update is due and available."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path


DEFAULT_REPO_URL = "https://github.com/lensetek/Paten-Sederhana-Agent-Skills.git"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def read_state(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def write_state(path: Path, state: dict) -> None:
    path.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")


def remote_head(repo_url: str, ref: str) -> str:
    result = subprocess.run(
        ["git", "ls-remote", repo_url, ref],
        check=True,
        capture_output=True,
        text=True,
    )
    first = result.stdout.strip().splitlines()[0]
    return first.split()[0]


def main() -> int:
    skill_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-url", default=os.environ.get("PATEN_SKILL_REPO_URL", DEFAULT_REPO_URL))
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--state-file", default=str(skill_dir / ".update_state.json"))
    parser.add_argument("--min-interval-hours", type=float, default=24)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    state_path = Path(args.state_file)
    state = read_state(state_path)
    now = utc_now()
    last_checked = parse_time(state.get("last_checked_at"))
    due_at = (last_checked + timedelta(hours=args.min_interval_hours)) if last_checked else None

    if not args.force and due_at and now < due_at:
        print(json.dumps({
            "status": "skipped_not_due",
            "checked": False,
            "next_check_at": due_at.isoformat(),
            "last_remote_head": state.get("last_remote_head"),
            "last_installed_head": state.get("last_installed_head"),
        }, indent=2))
        return 0

    if not args.repo_url:
        print(json.dumps({
            "status": "not_configured",
            "checked": False,
            "message": "Set --repo-url or PATEN_SKILL_REPO_URL after the GitHub repo exists.",
        }, indent=2))
        return 0

    try:
        head = remote_head(args.repo_url, args.ref)
    except Exception as exc:
        print(json.dumps({
            "status": "check_failed",
            "checked": True,
            "repo_url": args.repo_url,
            "error": str(exc),
        }, indent=2))
        return 2

    installed = state.get("last_installed_head")
    state.update({
        "repo_url": args.repo_url,
        "ref": args.ref,
        "last_checked_at": now.isoformat(),
        "last_remote_head": head,
    })
    if not installed:
        state["last_installed_head"] = head
        installed = head
    write_state(state_path, state)

    print(json.dumps({
        "status": "checked",
        "checked": True,
        "repo_url": args.repo_url,
        "remote_head": head,
        "last_installed_head": installed,
        "update_available": head != installed,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
