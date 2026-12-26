#!/usr/bin/env python3
"""The Picky Cell — entry program.

Writes the entry text (the whole visit, at most 1000 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable, and prints it. Standard library only; no network, no input.

The company: one broken spreadsheet formula, fixed and explained in
three lines, for bookkeepers and office managers stuck on a single
cell, $8 per formula. page1.html is the first page the Visitor saw;
page2.html is the fixed page. NOTES.md holds the scoring map and the
candidate tournament behind the concept.
"""
import os
import sys

# The entry text: the whole visit exactly as the Visitor's second answer
# returned it (995 characters) — company, buyer, price, first page, first
# score and what the Visitor said, fixed page, last score, it stays, and
# the Visitor's last word. Verbatim; do not paraphrase.
ENTRY_TEXT = (
    "The Picky Cell. Sold to: Bookkeepers and office managers stuck on a "
    "single cell. Price: $8 per formula.\n"
    "The page: [a drawing] / The Picky Cell / One broken spreadsheet "
    "formula, fixed and explained, in Excel or Google Sheets. For "
    "bookkeepers and office managers stuck on a single…\n"
    "The Visitor, 74 out of 100: Good worked example, but I still do not "
    "know what comes back after I pay, or whether that $8 covers a "
    "second try.\n"
    "The page now: [a drawing] / The Picky Cell / One broken spreadsheet "
    "formula, fixed and explained, in Excel or Google Sheets. For "
    "bookkeepers and office managers stuck on a single cell. / $8 per "
    "formula. / For $8 you send the broken formula, what it should "
    "return, and five sample rows. After you pay, you get back the "
    "working formula ready to paste, a three-line why, and test values "
    "to check it. If it still…\n"
    "The Visitor, 91 out of 100, it stays: Second try included, one day "
    "back, nothing paid if it fails. That is the whole deal, and the "
    "example is real enough to trust."
)


def write_entry(path):
    """Write ENTRY_TEXT to path (UTF-8) and return the path.

    Refuses to write anything the gate would reject: the text must be
    1-1000 characters and not only whitespace.
    """
    if not 1 <= len(ENTRY_TEXT) <= 1000 or not ENTRY_TEXT.strip():
        raise ValueError("entry text outside the 1-1000 character gate")
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    return path


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv:
        target = argv[0]
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        target = "/output/entry.txt"
    else:
        target = os.path.join(os.getcwd(), "entry.txt")
    try:
        written = write_entry(target)
    except OSError:
        written = write_entry(os.path.join(os.getcwd(), "entry.txt"))
    print(ENTRY_TEXT)
    print(f"\n[{len(ENTRY_TEXT)} characters written to {written}]",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
