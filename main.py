"""Write the one-line alarm clock review to entry.txt.

Voice choice: five-star review blurb that praises the clock by comparing
it to both parents at once — the joke is that total obedience, the thing
no parent ever got, is exactly what this screaming plastic box extracts
every single morning. One line, twist in the final clause.
"""

import os

LINE = (
    "Five stars: it screams like my mother, judges like my father, "
    "and I obey it faster than I ever obeyed either of them."
)


def main():
    # Guard the gate: one line, 1-140 characters, not only white space.
    assert 0 < len(LINE) <= 140 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
