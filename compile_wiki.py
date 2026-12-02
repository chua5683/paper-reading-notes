#!/usr/bin/env python3
"""
LLM Wiki Compiler - "Compile, Don't Retrieve"
Automates the creation and maintenance of a personal knowledge base.
Inspired by Andrej Karpathy's LLM Wiki concept.
"""

import os
import sys
import json
import hashlib
from datetime import datetime
from pathlib import Path

# Try to import the Google GenAI SDK
try:
    from google import genai
    from google.genai import types
    SDK_AVAILABLE = True
except ImportError:
    SDK_AVAILABLE = False


# Configuration Paths
BASE_DIR = Path(__file__).parent.resolve()
RAW_DIR = BASE_DIR / "raw_sources"
TOPICS_DIR = BASE_DIR / "topics"
CONCEPTS_DIR = BASE_DIR / "concepts"
MANIFEST_PATH = BASE_DIR / ".manifest.json"

TOPIC_FOLDERS = [
    "01-foundations-and-information-theory",
    "02-sequence-modeling-and-rnns",
    "03-attention-and-transformers",
    "04-computer-vision-and-cnns",
    "05-memory-reasoning-and-graphs",
    "06-scaling-systems-and-llms",
    "07-generative-models-and-diffusion",
    "08-speech-and-multimodal",
    "09-recommendation-systems",
    "10-search-and-ranking",
    "11-ai-agent-systems",
]


def setup_directories():
    """Initializes repository directory structure if missing."""
    for folder in [RAW_DIR, TOPICS_DIR, CONCEPTS_DIR]:
        folder.mkdir(parents=True, exist_ok=True)
    for topic in TOPIC_FOLDERS:
        (TOPICS_DIR / topic).mkdir(parents=True, exist_ok=True)
    print(f"📂 Folders initialized at: {BASE_DIR}")


def get_file_hash(file_path: Path) -> str:
    """Calculates SHA-256 hash of a file to detect changes."""
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()


def load_manifest() -> dict:
    """Loads manifest tracking compiled files."""
    if MANIFEST_PATH.exists():
        try:
            with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"⚠️ Error loading manifest: {e}. Reinitializing.")
    return {}


def save_manifest(manifest: dict):
    """Saves updated manifest to disk."""
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)


def check_api_key() -> str:
    """Checks if the required Gemini API key is available."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("❌ Error: GEMINI_API_KEY environment variable not found.")
        print("💡 Solution: Set it using `export GEMINI_API_KEY='your-key'` before running this script.")
        sys.exit(1)
    return api_key


def compile_source(client: genai.Client, file_path: Path) -> dict:
    """Sends raw text to Gemini to compile it into structured Markdown notes."""
    print(f"🧬 Compiling: {file_path.name}...")

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # System instruction guiding the compiler LLM
    topics_list = ", ".join(TOPIC_FOLDERS)
    system_instruction = (
        "You are an advanced knowledge compiler. Your job is to read raw notes or articles and "
        "compile them into clean, structured Markdown for a GitHub + Obsidian paper-reading repository. "
        "Adhere to these rules:\n"
        "1. Identify if this source is primarily a 'paper' (academic literature) or a 'concept' (ideas, math, coding definitions).\n"
        "2. Format the response strictly as a JSON object containing:\n"
        "   - 'category': either 'paper' or 'concept'\n"
        f"   - 'topic': if category is 'paper', choose the best matching folder from [{topics_list}]\n"
        "   - 'file_name': a clean hyphenated string (e.g., 'VQ-GAN-2021' or 'Latent-Diffusion-Models')\n"
        "   - 'markdown_content': a complete, high-quality, beautifully formatted Markdown file with YAML frontmatter and standard relative Markdown links.\n"
        "   - 'entities_to_link': a list of key concepts or papers mentioned that should be cross-linked or created."
    )

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"Raw Source Material:\n\n{content}",
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                temperature=0.2,
            )
        )
        
        # Parse the JSON response
        result = json.loads(response.text)
        return result
    except Exception as e:
        print(f"❌ Failed to compile {file_path.name}: {e}")
        return {}


def write_compiled_file(result: dict) -> Path:
    """Writes the compiled Markdown page to the appropriate topic or concept directory."""
    category = result.get("category", "concept")
    topic = result.get("topic", "06-scaling-systems-and-llms")
    file_name = result.get("file_name", "untitled").strip()
    content = result.get("markdown_content", "")

    if not file_name.endswith(".md"):
        file_name += ".md"

    if category == "paper":
        topic_dir = TOPICS_DIR / (topic if topic in TOPIC_FOLDERS else "06-scaling-systems-and-llms")
        topic_dir.mkdir(parents=True, exist_ok=True)
        target_path = topic_dir / file_name
        rel_display = f"topics/{topic_dir.name}/{file_name}"
    else:
        target_path = CONCEPTS_DIR / file_name
        rel_display = f"concepts/{file_name}"

    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"💾 Written to: {rel_display}")
    return target_path


def main():
    setup_directories()

    if not SDK_AVAILABLE:
        print("❌ Error: `google-genai` SDK is not installed in the active environment.")
        print("💡 Solution: Install it by running:")
        print("   pip install google-genai")
        print("\nAlternatively, you can place raw notes in raw_sources/ and instruct an AI assistant")
        print("to compile them for you using the guidelines in docs/WIKI_SPEC.md.")
        sys.exit(1)

    api_key = check_api_key()
    client = genai.Client(api_key=api_key)
    manifest = load_manifest()
    
    # Scan raw sources folder
    raw_files = list(RAW_DIR.glob("*"))
    new_files_compiled = 0

    if not raw_files:
        print(f"\nℹ️ Raw sources folder is empty: {RAW_DIR}")
        print("👉 Drop some text files, paper transcripts, or clippings there and run this script again!")
        return

    for file_path in raw_files:
        if file_path.is_dir() or file_path.name.startswith("."):
            continue

        file_hash = get_file_hash(file_path)
        
        # Check if already compiled and unchanged
        if file_path.name in manifest and manifest[file_path.name]["hash"] == file_hash:
            continue

        # Compile file
        result = compile_source(client, file_path)
        if result:
            write_compiled_file(result)
            manifest[file_path.name] = {
                "hash": file_hash,
                "compiled_at": datetime.now().isoformat()
            }
            new_files_compiled += 1

    if new_files_compiled > 0:
        save_manifest(manifest)
        print(f"\n🎉 Done! Successfully compiled {new_files_compiled} new sources. Remember to update the topic README.md!")
    else:
        print("\n✨ All raw files are up to date. No compilation needed.")


if __name__ == "__main__":
    main()
