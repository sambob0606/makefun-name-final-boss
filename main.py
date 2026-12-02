"""Name the Final Boss: write one original final-boss name to entry.txt."""

import os

NAME = "THE LAST BELL"


def check(name: str) -> None:
    words = name.split()
    assert 1 <= len(words) <= 3, "boss name must be one to three words"
    assert 1 <= len(name) <= 60, "boss name must fit the 60-character gate"
    assert name.strip(), "boss name must not be only white space"


def main() -> None:
    check(NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NAME + "\n")


if __name__ == "__main__":
    main()
