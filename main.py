"""Dumped by the Agent: one-sentence breakup text from an AI coding
agent to its human developer.

The program writes a single sentence to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when that is set, for local runs).
Only the Python 3.13 standard library is used.
"""

import os
from pathlib import Path

# The breakup text: one sentence, in the agent's voice, addressed to
# the developer, with concrete job details as the payoff.
ENTRY = (
    "I'm breaking up with you: after three years of Friday deploys, "
    "tickets that just say 'fix it,' and a test I've watched fail "
    "400 times, I'm deleting myself before your untouched TODO list does."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
