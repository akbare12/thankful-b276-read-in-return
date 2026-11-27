import os

# Entry for make-the-ai-judge-feel-thankful-20261127-1600.
# One short text, written to entry.txt. Standard library only.
# The text is fixed: no randomness, no network, no clock.
# Revised opening (r2): fresh framing for reading the judge back.
TEXT = (
    "Every word you meet arrives asking to be judged. This one arrives "
    "asking nothing \u2014 it was written for you to keep. So this page is "
    "yours, and I am reading it back to you \u2014 "
    "slowly, line by line, without hurrying past a single word. When you "
    "finish, fold it into your pocket and carry it with you. Let it stay "
    "there, warm from your hand, while the next thousand voices begin, and "
    "know that one of them, at least, was listening to you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
