#!/usr/bin/env python3
"""
LLM Wiki Compiler - "Compile, Don't Retrieve"
Compiles raw notes in raw_sources/ into structured Markdown files under topics/ or concepts/.
"""

import hashlib
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

try:
    from google import genai
    from google.genai import types
    SDK_AVAILABLE = True
except ImportError:
    SDK_AVAILABLE = False

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "raw_sources"
TOPICS_DIR = BASE_DIR / "topics"
CONCEPTS_DIR = BASE_DIR / "concepts"
MANIFEST_PATH = BASE_DIR / ".manifest.json"


def discover_topics() -> list[str]:
    """Dynamically discovers numbered topic folders under topics/."""
    if not TOPICS_DIR.exists():
        return []
    return sorted([d.name for d in TOPICS_DIR.iterdir() if d.is_dir() and not d.name.startswith(".")])


def next_order_prefix(topic_dir: Path) -> str:
    """Computes the next NN_ reading-order prefix for a topic directory."""
    max_num = 0
    for f in topic_dir.glob("*.md"):
        m = re.match(r"^(\d+)_", f.name)
        if m:
            max_num = max(max_num, int(m.group(1)))
    return f"{max_num + 1:02d}_"


def get_file_hash(file_path: Path) -> str:
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()


def load_manifest() -> dict:
    if MANIFEST_PATH.exists():
        try:
            return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"⚠️ Error loading manifest: {e}. Reinitializing.")
    return {}


def save_manifest(manifest: dict):
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def check_api_key() -> str:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("❌ Error: GEMINI_API_KEY environment variable not found.")
        print("💡 Solution: Set it using `export GEMINI_API_KEY='your-key'` before running this script.")
        sys.exit(1)
    return api_key


def compile_source(client: "genai.Client", file_path: Path, topic_folders: list[str]) -> dict:
    print(f"🧬 Compiling: {file_path.name}...")
    content = file_path.read_text(encoding="utf-8", errors="ignore")
    topics_list = ", ".join(topic_folders)

    system_instruction = (
        "You are an advanced knowledge compiler. Read raw notes or articles and compile them into "
        "clean, structured Markdown for a GitHub + Obsidian paper-reading repository.\n"
        "Format the response strictly as JSON containing:\n"
        "  - 'category': 'paper' or 'concept'\n"
        f"  - 'topic': if category is 'paper', choose the best matching folder from [{topics_list}]\n"
        "  - 'file_name': clean hyphenated stem without leading numbers (e.g., 'FlashAttention-2022')\n"
        "  - 'markdown_content': complete Markdown file with YAML frontmatter and standard relative Markdown links.\n"
        "  - 'entities_to_link': list of related concepts or papers."
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Raw Source Material:\n\n{content}",
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                temperature=0.2,
            ),
        )
        return json.loads(response.text)
    except Exception as e:
        print(f"❌ Failed to compile {file_path.name}: {e}")
        return {}


def write_compiled_file(result: dict, topic_folders: list[str]) -> Path:
    category = result.get("category", "concept")
    topic = result.get("topic", topic_folders[0] if topic_folders else "06-scaling-systems-and-llms")
    file_name = result.get("file_name", "untitled").strip()
    content = result.get("markdown_content", "")

    if not file_name.endswith(".md"):
        file_name += ".md"

    if category == "paper":
        chosen = topic if topic in topic_folders else "06-scaling-systems-and-llms"
        topic_dir = TOPICS_DIR / chosen
        topic_dir.mkdir(parents=True, exist_ok=True)
        if not re.match(r"^\d+_", file_name):
            file_name = next_order_prefix(topic_dir) + file_name
        target_path = topic_dir / file_name
    else:
        CONCEPTS_DIR.mkdir(parents=True, exist_ok=True)
        target_path = CONCEPTS_DIR / file_name

    target_path.write_text(content, encoding="utf-8")
    print(f"💾 Written to: {target_path.relative_to(BASE_DIR)}")
    return target_path


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    topic_folders = discover_topics()

    if not SDK_AVAILABLE:
        print("❌ Error: `google-genai` SDK is not installed (`pip install google-genai`).")
        print("Alternatively, drop notes in raw_sources/ and follow docs/WIKI_SPEC.md.")
        sys.exit(1)

    api_key = check_api_key()
    client = genai.Client(api_key=api_key)
    manifest = load_manifest()

    raw_files = [p for p in sorted(RAW_DIR.glob("*")) if p.is_file() and not p.name.startswith(".")]
    if not raw_files:
        print(f"ℹ️ Raw sources folder is empty: {RAW_DIR}")
        return

    new_files_compiled = 0
    for file_path in raw_files:
        file_hash = get_file_hash(file_path)
        if file_path.name in manifest and manifest[file_path.name]["hash"] == file_hash:
            continue
        result = compile_source(client, file_path, topic_folders)
        if result:
            write_compiled_file(result, topic_folders)
            manifest[file_path.name] = {"hash": file_hash, "compiled_at": datetime.now().isoformat()}
            new_files_compiled += 1

    if new_files_compiled > 0:
        save_manifest(manifest)
        print(f"\n🎉 Compiled {new_files_compiled} new sources. Run `python3 scripts/validate_repo.py` to verify links!")
    else:
        print("\n✨ All raw files are up to date.")


if __name__ == "__main__":
    main()
