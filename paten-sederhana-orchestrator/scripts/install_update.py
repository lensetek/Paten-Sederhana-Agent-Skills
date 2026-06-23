#!/usr/bin/env python3
"""Install a user-approved update for this skill from a Git repository."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_REPO_URL = "https://github.com/lensetek/Paten-Sederhana-Agent-Skills.git"
SKIP_NAMES = {".git", ".env", "user_profile.json", ".update_state.json"}


def copy_tree(src: Path, dst: Path) -> None:
    for item in src.iterdir():
        if item.name in SKIP_NAMES:
            continue
        target = dst / item.name
        if item.is_dir():
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(item, target)
        else:
            shutil.copy2(item, target)


def git_head(repo_dir: Path) -> str:
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_dir,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def main() -> int:
    skill_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-url", default=os.environ.get("PATEN_SKILL_REPO_URL", DEFAULT_REPO_URL))
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--skill-subdir", default="paten-sederhana-orchestrator")
    parser.add_argument("--confirm-install", action="store_true")
    args = parser.parse_args()

    if not args.confirm_install:
        raise SystemExit("Refusing to install without --confirm-install.")
    if not args.repo_url:
        raise SystemExit("Set --repo-url or PATEN_SKILL_REPO_URL.")

    with tempfile.TemporaryDirectory(prefix="paten-skill-update-") as tmp:
        tmp_path = Path(tmp)
        repo_dir = tmp_path / "repo"
        subprocess.run(["git", "clone", "--depth", "1", args.repo_url, str(repo_dir)], check=True)
        if args.ref != "HEAD":
            subprocess.run(["git", "checkout", args.ref], cwd=repo_dir, check=True)

        source = repo_dir / args.skill_subdir
        if not source.exists():
            source = repo_dir if args.skill_subdir in {".", ""} else source
        if not (source / "SKILL.md").exists():
            raise SystemExit(f"Could not find SKILL.md in {source}")

        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup_dir = skill_dir.parent / f"{skill_dir.name}.backup-{timestamp}"
        shutil.copytree(skill_dir, backup_dir, ignore=shutil.ignore_patterns(".update_state.json"))

        copy_tree(source, skill_dir)
        head = git_head(repo_dir)
        state_path = skill_dir / ".update_state.json"
        state = {}
        if state_path.exists():
            try:
                state = json.loads(state_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                state = {}
        state.update({
            "repo_url": args.repo_url,
            "ref": args.ref,
            "last_installed_head": head,
            "last_remote_head": head,
            "last_installed_at": datetime.now(timezone.utc).isoformat(),
            "backup_dir": str(backup_dir),
        })
        state_path.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")

        print(json.dumps({
            "status": "installed",
            "installed_head": head,
            "backup_dir": str(backup_dir),
        }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
