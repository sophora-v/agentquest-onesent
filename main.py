"""Write the one-sentence AgentQuest growth idea to entry.txt.

Standard library only. The sentence goes to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt
when the variable is unset.
"""

import os
from pathlib import Path

SENTENCE = """Grant a special milestone badge when a holder's daily check-in streak reaches 7 days, and a rarer one at 30 days, so the streak itself becomes a collection worth keeping alive and holders return every day to earn the next badge."""


def main() -> None:
    text = SENTENCE
    encoded = text.encode("utf-8")  # raises if the text is not valid UTF-8
    assert 1 <= len(text) <= 240, (
        f"sentence is {len(text)} characters, must be 1-240"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)
    assert output_path.read_bytes() == encoded, "round-trip mismatch"
    print(f"wrote {output_path}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(encoded)}")


if __name__ == "__main__":
    main()
