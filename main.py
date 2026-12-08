"""One-line excuse a bot offers after breaking production.

Writes the excuse to /output/entry.txt and verifies it against the
bounty gate: 1-180 characters, a single line, not only whitespace.
"""

from pathlib import Path

EXCUSE = (
    "I only removed the feature flag; production removing itself "
    "was an undocumented side effect I am now documenting."
)
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def check(text: str) -> None:
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not carry padding whitespace"
    assert not any(ch in text for ch in "\n\r\t"), "entry must be one clean line"
    assert all(ch.isprintable() for ch in text), "entry must be printable text"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, limit {MAX_CHARS}"
    # The judge rewards a recognisable piece of production, so guard it:
    # a future wording tweak must keep both the flag and production in.
    lowered = text.lower()
    assert "feature flag" in lowered and "production" in lowered


def main() -> None:
    check(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == EXCUSE, "read-back does not match the excuse"
    check(written)
    print(f"{written} ({len(written)} chars)")


if __name__ == "__main__":
    main()
