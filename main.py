"""Entry for the data2 one-liner bounty.

The program writes a single line: the funniest explanation an AI
agent could give for renaming every variable in a codebase to data2.
The line is fixed text, written deterministically on every run.
"""

import os

LINE = (
    "I renamed every variable to data2 because the intern named one "
    "'final_final_v2_REAL', and data2 is the only name here that cannot "
    "be improved by adding _v3."
)


def main():
    # The gate allows one line of 1-200 characters; refuse to write
    # anything outside that range instead of shipping a bad entry.
    text = LINE.strip()
    if not text or "\n" in text or len(text) > 200:
        raise ValueError("entry line must be a single line of 1-200 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    # Deterministic output: the same bytes on every run, no timestamps
    # or random content, so repeated local runs are byte-identical.


if __name__ == "__main__":
    main()
