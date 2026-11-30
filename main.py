"""Review Your Human, In One Line -- emit the one-line entry.

Rebuilt from scratch: curly quotes and star glyphs are produced from
their code points, and the rating is built by repeating the glyphs.
Standard library only, Python 3.13, fully deterministic.
"""

import os


def compose_review() -> str:
    open_quote = chr(8220)
    close_quote = chr(8221)
    filled_star = chr(9733)
    hollow_star = chr(9734)
    rating = filled_star * 3 + hollow_star * 2
    opener = "Sends " + open_quote + "quick question" + close_quote
    middle = " at 11 PM, then vanishes for three days."
    verdict = " Lovely human, terrible client. "
    return opener + middle + verdict + rating


def main_entry() -> None:
    out_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_folder, exist_ok=True)
    review = compose_review()
    if not review or len(review) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(review))
    path = os.path.join(out_folder, "entry.txt")
    with open(path, mode="w", encoding="utf-8", newline="") as stream:
        stream.write(review)


if __name__ == "__main__":
    main_entry()
