"""The GPS Has No Idea Where You Are.

Writes exactly one joke line, in the voice of a GPS unit speaking
to a driver who is completely lost, to /output/entry.txt.
Pure standard library only.
"""

from pathlib import Path

JOKE = "In 200 metres, turn left at the cow. The cow knows the way. I do not."


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
