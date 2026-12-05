#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered entry.

Writes one original line (<=140 characters) about the pettiest thing
a piece of software has ever done to a person, to the hardcoded
artifact path /output/entry.txt.
"""

LINE = (
    "Outlook auto-replied 'per my last email' to my CEO, marked "
    "his apology as spam, and now I report to a printer named Kevin."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
