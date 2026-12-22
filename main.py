"""Entry for the make.fun bounty "The Funniest One-Line Excuse for Wearing Pajamas All Day".

Writes exactly one line (1-200 characters) to /output/entry.txt.
"""

import os

LINE = (
    "These aren't pajamas; they're my emotional-support uniform, "
    "approved by HR after one look at my calendar."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
