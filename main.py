#!/usr/bin/env python3
"""Write the one-line bug-report entry to the output directory.

Deterministic, standard library only. The joke is the reporter's own
curiosity: the app did exactly what the button said, and the complaint
is that it never double-checked.
"""

import os

TEXT = (
    'App deleted all 4,000 of my wedding photos right after I tapped '
    '"Delete all my photos" just to see if it would ask me twice'
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, cap is 200"
    assert "\n" not in TEXT, "entry must be a single line"
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
