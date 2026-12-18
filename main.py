"""Cat out-of-office auto-reply entry.

Writes one short funny line (<=200 chars) to /output/entry.txt,
falling back to ./entry.txt when /output is not available locally.
"""

import os

ENTRY = (
    "Out of office: my human is on vacation, so I'm napping on their "
    "keyboard until further notice—urgent matters may be knocked off the desk."
)


def main() -> None:
    # Single line, cat voice: nap first, desk-clearing for emergencies.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
