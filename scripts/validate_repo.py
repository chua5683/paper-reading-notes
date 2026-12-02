#!/usr/bin/env python3
"""
Repository Health Validator
Verifies:
  1. Zero broken relative Markdown links across all .md files
  2. Every topic folder contains README.md and 00_EVOLUTION.md
  3. Every paper note follows the NN_ reading-order prefix convention (01_, 02_, ...)
  4. Every paper note's YAML `topic:` frontmatter matches its parent folder
"""

import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TOPICS_DIR = BASE_DIR / "topics"
LINK_RE = re.compile(r"(?<!`)\[[^\]]+\]\(([^)]+)\)(?!`)")
TOPIC_FM_RE = re.compile(r'^topic:\s*"([^"]+)"', re.MULTILINE)


def validate() -> int:
    errors: list[str] = []

    md_files = sorted(BASE_DIR.rglob("*.md"))
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = target.split("#", 1)[0]
            if not rel:
                continue
            resolved = (f.parent / rel).resolve()
            if not resolved.exists():
                errors.append(f"BROKEN LINK: {f.relative_to(BASE_DIR)} -> {target}")

    topics = sorted([d for d in TOPICS_DIR.iterdir() if d.is_dir() and not d.name.startswith(".")])
    total_notes = 0
    for topic_dir in topics:
        if not (topic_dir / "README.md").exists():
            errors.append(f"MISSING README: {topic_dir.relative_to(BASE_DIR)}")
        if not (topic_dir / "00_EVOLUTION.md").exists():
            errors.append(f"MISSING EVOLUTION: {topic_dir.relative_to(BASE_DIR)}")

        notes = sorted([p for p in topic_dir.glob("*.md") if p.name not in ("README.md", "00_EVOLUTION.md")])
        expected_nums = list(range(1, len(notes) + 1))
        actual_nums = []
        for note in notes:
            total_notes += 1
            m = re.match(r"^(\d{2})_(.+)\.md$", note.name)
            if not m:
                errors.append(f"BAD FILENAME (missing NN_ prefix): {note.relative_to(BASE_DIR)}")
            else:
                actual_nums.append(int(m.group(1)))
                if re.match(r"^20\d{2}-", m.group(2)):
                    errors.append(f"INCONSISTENT FILENAME (starts with year instead of title): {note.relative_to(BASE_DIR)}")

            text = note.read_text(encoding="utf-8")
            fm_match = TOPIC_FM_RE.search(text)
            if fm_match and fm_match.group(1) != topic_dir.name:
                errors.append(
                    f"FRONTMATTER MISMATCH: {note.relative_to(BASE_DIR)} "
                    f"(topic='{fm_match.group(1)}', folder='{topic_dir.name}')"
                )

        if actual_nums and actual_nums != expected_nums:
            errors.append(
                f"NON-CONTIGUOUS ORDER in {topic_dir.name}: got {actual_nums}, expected {expected_nums}"
            )

    print(f"Topics validated:      {len(topics)}")
    print(f"Paper/digest notes:    {total_notes}")
    print(f"Total Markdown files:  {len(md_files)}")
    print(f"Validation errors:     {len(errors)}")
    for err in errors:
        print(f"  ❌ {err}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(validate())
