"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in
the Rain -- a make.fun bounty entry.

Writes one single line to entry.txt in the output directory
(1-280 characters, the bounty gate). The identical bytes are written
on every run.

The umbrella speaks for itself: it did not vanish, it made a
decision. One gust of wind, ribs held together by optimism, and
the taxi floor chosen on purpose -- concrete umbrella detail
(wind fear, broken ribs, left in a taxi) in a single quotable
excuse, told in the umbrella's own voice.
"""

import os

TEXT = (
    "I didn't vanish; I saw one gust of wind, remembered my ribs "
    "are held together by optimism, and chose the taxi floor."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
