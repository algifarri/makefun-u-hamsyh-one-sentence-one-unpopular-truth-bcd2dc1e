# SPDX-License-Identifier: MIT
"""One Sentence, One Unpopular Truth — make.fun bounty entry.

Writes a single brutally honest, slightly unpopular truth about everyday
life to /output/entry.txt: one sentence, 72 characters, UTF-8.
Deterministic, standard library only, no network, no input files.
"""

import os

LINE = "Most meetings exist so that nobody has to be the one person who decides."
# One sentence, 72 characters: the meeting exists so no single person has
# to own the decision — the truth everyone in the room quietly knows.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
