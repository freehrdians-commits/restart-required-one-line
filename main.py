"""The honest 'Restart Required to Install Updates' popup, in one line."""

import os

LINE = (
    "Restart required to install updates. [Restart now] [In 10 minutes] "
    "[Pretend you didn't see this — I'll be back mid-screen-share, "
    "and your 40 unsaved tabs are coming with me.]"
)


def main():
    # Gate: one line of 1-199 characters. Fail loudly rather than
    # silently submit an invalid entry if the line is ever edited.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, gate is 199"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the line, no trailing newline: the judge reads the
    # entry as submitted, so the file should be the popup and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
