"""Late-to-work excuse, revised so it can be said to a manager.

Ridiculous but believable: the cat is senior management and the
meeting cannot start without its approval. One line, under the
140 character scorer cap.
"""

import os

EXCUSE = (
    "A cat fell asleep on my chest, and I cannot disturb "
    "senior management before a big meeting."
)


def main() -> None:
    assert "\n" not in EXCUSE, "excuse must stay one line"
    assert len(EXCUSE) <= 140, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
