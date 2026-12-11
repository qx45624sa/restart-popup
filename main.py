"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup line (<= 199 characters) to
/output/entry.txt. Deterministic, standard library only: no network,
no randomness, no wall-clock time.
"""

import os

LINE = (
    "Restart required to install updates: your 40 unsaved tabs, "
    "the report due in an hour, and the code you haven't committed "
    "will now close. The update changes nothing you can see."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE + "\n"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the line plus one newline.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the line"
    print(f"wrote entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
