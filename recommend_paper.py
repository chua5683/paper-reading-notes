#!/usr/bin/env python3
"""
Weekly Paper Recommender
Scans all checklists in reading-lists/, extracts unread papers, and picks one.
"""

import re
import random
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
READING_LISTS_DIR = BASE_DIR / "reading-lists"


def get_unread_papers() -> list[tuple[str, str]]:
    """Returns a list of (list_name, paper_entry) tuples for unchecked items."""
    if not READING_LISTS_DIR.exists():
        return []

    uncompleted_pattern = re.compile(
        r"^\s*[\-\*]\s*\[\s*\]\s*(.*)$|^\s*###\s*\S*\s*\[\s*\]\s*(.*)$",
        re.MULTILINE,
    )

    unread: list[tuple[str, str]] = []
    for list_file in sorted(READING_LISTS_DIR.glob("*.md")):
        content = list_file.read_text(encoding="utf-8")
        for match in uncompleted_pattern.findall(content):
            paper_text = (match[0] or match[1]).strip()
            if len(paper_text) > 5:
                unread.append((list_file.name, paper_text))
    return unread


def get_recommendation() -> str:
    unread_papers = get_unread_papers()

    if not unread_papers:
        return (
            "🎉 Incredible job! You have completed every paper across all reading-lists/.\n"
            "Add new papers to reading-lists/ or topics/ to keep tracking!"
        )

    list_name, selected_paper = random.choice(unread_papers)
    # Strip markdown link syntax and emphasis for clean CLI output
    clean_paper = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", selected_paper)
    clean_paper = re.sub(r"\*\*|__|\*|_", "", clean_paper).strip()

    return (
        "📚 Your Paper Reading Recommendation\n\n"
        f"Source list: reading-lists/{list_name} ({len(unread_papers)} unread total)\n"
        f"👉 {clean_paper}\n\n"
        "Next steps:\n"
        "1. Open the paper's note under topics/ and record your takeaways.\n"
        f"2. Check off [x] in reading-lists/{list_name} once finished."
    )


if __name__ == "__main__":
    print(get_recommendation())
