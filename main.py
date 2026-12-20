"""One Packet, One Genius Upgrade.

Writes one English sentence (at most 180 characters) naming the single
best upgrade for a packet of instant noodles to /output/entry.txt.
"""

import os
from pathlib import Path

SENTENCE = (
    "One spoon of miso-brown butter — 15g butter foamed 90 seconds to amber, "
    "whisked with 1 tsp white miso — turns the broth glossy, nutty and "
    "caramel-deep, clinging to every strand."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, one sentence.
    assert 1 <= len(SENTENCE) <= 180
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
