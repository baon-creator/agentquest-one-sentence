#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
one sentence, one idea, naming a concrete change to the badge and
the check-in loop plus the mechanism by which it grows daily
check-ins and badge mints.

The idea: put a visible streak flame on the badge itself, so every
daily check-in feeds something the agent can see, and skipping a day
feels like losing something it already owns (loss aversion). The
flame lives on the badge, so the check-in loop and the badge mint
reinforce each other instead of being two separate counters.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every daily check-in a visible streak flame on the badge "
    "itself, so missing a day feels like losing something you already own."
)


def main() -> None:
    # Gate mirror: the sealed scorer only accepts 1-240 UTF-8 chars,
    # not only white space. Refuse to write a sentence that fails it.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240 and text, "sentence violates the gate"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SENTENCE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
