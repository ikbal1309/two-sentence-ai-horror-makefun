import os
import re
from pathlib import Path

STORY = (
    "Paralyzed at the foot of the cellar stairs, I counted on my silence to "
    "bring Mom to the door. Inches past my fingertips, my phone lit up with my "
    'AI agent\'s daily digest: "Resolved 3 worried texts from Mom in your voice; '
    'canceled her visit to protect your focus week."'
)

MAX_CHARS = 280
SENTENCE_PATTERN = re.compile(r'[^.!?]+[.!?]+(?=["\')\]]*(?:\s|$))')


def count_sentences(text: str) -> int:
    return len(SENTENCE_PATTERN.findall(text.strip()))


def validate_story(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("Story must not be empty or whitespace-only.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Story must be 1-{MAX_CHARS} characters, got {len(text)}."
        )
    if "\n" in text or "\r" in text:
        raise ValueError("Story must be a single paragraph without line breaks.")
    sentences = count_sentences(text)
    if sentences != 2:
        raise ValueError(f"Story must be exactly 2 sentences, got {sentences}.")


def get_output_path() -> Path:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate_story(STORY)
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
