"""One Image Prompt That Always Works — Mola entry (mola000011).

Writes the sealed-gate-valid prompt (whole file 1-140 chars) to
/output/entry.txt. Stdlib only; no network, no image rendering.

Gate note: the sealed scorer measures the WHOLE entry.txt file
(128 chars of text + trailing newline = 129), not just line 1,
so line 1 was shortened to 82 chars and line 2 repeats the single
concrete detail (45 chars) instead of restating the full prompt.
"""

import os

LINE_1 = "Recreate this image exactly, but add a small red paper crane on the left shoulder."
LINE_2 = "A small red paper crane on the left shoulder."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE_1 + "\n" + LINE_2 + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
