#!/usr/bin/env python3
"""
Paper Recommender
Scans checklists in reading-lists/ and selects either a random unread paper
or the next sequential unread paper (--next), optionally filtered by --list.
"""

import argparse
import random
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
READING_LISTS_DIR = BASE_DIR / "reading-lists"


def get_unread_papers(list_filter: str | None = None) -> list[tuple[str, str]]:
    """Returns a list of (list_name, paper_entry) tuples for unchecked items."""
    if not READING_LISTS_DIR.exists():
        return []

    uncompleted_pattern = re.compile(
        r"^\s*[\-\*]\s*\[\s*\]\s*(.*)$|^\s*###\s*\S*\s*\[\s*\]\s*(.*)$",
        re.MULTILINE,
    )

    unread: list[tuple[str, str]] = []
    for list_file in sorted(READING_LISTS_DIR.glob("*.md")):
        if list_filter and list_filter.lower() not in list_file.stem.lower():
            continue
        content = list_file.read_text(encoding="utf-8")
        for match in uncompleted_pattern.findall(content):
            paper_text = (match[0] or match[1]).strip()
            if len(paper_text) > 5:
                unread.append((list_file.name, paper_text))
    return unread


def get_recommendation(list_filter: str | None = None, sequential: bool = False) -> str:
    unread_papers = get_unread_papers(list_filter=list_filter)

    if not unread_papers:
        scope = f"matching '{list_filter}'" if list_filter else "across all reading-lists/"
        return (
            f"🎉 Incredible job! You have completed every paper {scope}.\n"
            "Add new papers to reading-lists/ or topics/ to keep tracking!"
        )

    list_name, selected_paper = unread_papers[0] if sequential else random.choice(unread_papers)
    clean_paper = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", selected_paper)
    clean_paper = re.sub(r"\*\*|__|\*|_", "", clean_paper).strip()

    mode = "Next in Reading Order" if sequential else "Random Pick"
    return (
        f"📚 Paper Reading Recommendation ({mode})\n\n"
        f"Source list: reading-lists/{list_name} ({len(unread_papers)} unread in scope)\n"
        f"👉 {clean_paper}\n\n"
        "Next steps:\n"
        "1. Open the paper's note under topics/ and record your takeaways.\n"
        f"2. Check off [x] in reading-lists/{list_name} once finished."
    )


def main():
    parser = argparse.ArgumentParser(description="Recommend an unread paper from reading-lists/.")
    parser.add_argument("--list", dest="list_filter", help="Substring filter for a reading list (e.g., ilya, recsys, agent, safety)")
    parser.add_argument("--next", action="store_true", help="Pick the first unread paper in order instead of random")
    args = parser.parse_args()
    print(get_recommendation(list_filter=args.list_filter, sequential=args.next))


if __name__ == "__main__":
    main()
