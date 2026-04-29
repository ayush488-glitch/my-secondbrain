#!/usr/bin/env python3
"""Create an LLMWiki starter vault from bundled skill assets."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
ASSET_DIR = SKILL_DIR / "assets" / "starter-vault"
EXAMPLE_DIR = SKILL_DIR / "assets" / "examples"


DIRECTORIES = [
    "raw/assets",
    "wiki/entities",
    "wiki/concepts",
    "wiki/sources",
    "wiki/syntheses",
    ".claude/commands",
]

TEMPLATE_FILES = [
    ("CLAUDE.md", "CLAUDE.md"),
    ("AGENTS.md", "AGENTS.md"),
    ("wiki/index.md", "wiki/index.md"),
    ("wiki/log.md", "wiki/log.md"),
    (".claude/commands/ingest.md", ".claude/commands/ingest.md"),
    (".claude/commands/query.md", ".claude/commands/query.md"),
    (".claude/commands/lint.md", ".claude/commands/lint.md"),
]


def expand_destination(raw_path: str) -> Path:
    return Path(raw_path).expanduser().resolve()


def copy_file(src: Path, dst: Path, *, force: bool, dry_run: bool) -> str:
    if dst.exists() and not force:
        return f"skip existing file: {dst}"
    if dry_run:
        action = "overwrite" if dst.exists() else "create"
        return f"{action} file: {dst}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return f"wrote file: {dst}"


def copy_tree(src: Path, dst: Path, *, force: bool, dry_run: bool) -> list[str]:
    messages: list[str] = []
    for source_path in sorted(src.rglob("*")):
        if source_path.is_dir():
            continue
        relative_path = source_path.relative_to(src)
        messages.append(copy_file(source_path, dst / relative_path, force=force, dry_run=dry_run))
    return messages


def create_vault(destination: Path, *, force: bool, dry_run: bool, include_examples: bool) -> list[str]:
    messages: list[str] = []
    destination_had_content = destination.exists() and any(destination.iterdir())

    for directory in DIRECTORIES:
        target = destination / directory
        if dry_run:
            messages.append(f"ensure directory: {target}")
        else:
            target.mkdir(parents=True, exist_ok=True)
            messages.append(f"ensured directory: {target}")

    for source_name, target_name in TEMPLATE_FILES:
        source = ASSET_DIR / source_name
        target = destination / target_name
        if not source.exists():
            raise FileNotFoundError(f"Missing bundled template: {source}")
        messages.append(copy_file(source, target, force=force, dry_run=dry_run))

    if include_examples:
        if not EXAMPLE_DIR.exists():
            raise FileNotFoundError(f"Missing bundled examples: {EXAMPLE_DIR}")
        example_force = force or not destination_had_content
        messages.extend(copy_tree(EXAMPLE_DIR, destination, force=example_force, dry_run=dry_run))

    return messages


def main() -> int:
    parser = argparse.ArgumentParser(description="Create an LLMWiki starter vault.")
    parser.add_argument("destination", help="Vault destination path, for example ~/Documents/LLMWiki")
    parser.add_argument("--force", action="store_true", help="Overwrite existing starter files")
    parser.add_argument("--dry-run", action="store_true", help="Print planned operations without writing")
    parser.add_argument("--include-examples", action="store_true", help="Copy fictional example raw/wiki pages")
    args = parser.parse_args()

    destination = expand_destination(args.destination)
    messages = create_vault(
        destination,
        force=args.force,
        dry_run=args.dry_run,
        include_examples=args.include_examples,
    )

    print(f"LLMWiki vault target: {destination}")
    for message in messages:
        print(f"- {message}")

    if args.dry_run:
        print("Dry run complete. No files were written.")
    else:
        print("Done. Open this folder in Obsidian, Claude Desktop, and Codex.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
