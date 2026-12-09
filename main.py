#!/usr/bin/env python3
"""Friday 5PM hotfix commit subject.

Writes one deterministic line to /output/entry.txt. The subject names
what broke (every search query returned socks) and the fix (index
rebuilt); the humour comes from the hour itself -- the weekend saved
at the last minute -- not from a bolted-on pun. Winner of the internal
duel recorded in DUEL.md.
"""

import os

LINE = "fix(search): every query returned socks; index rebuilt, weekend saved"  # 69 chars


def main() -> None:
    # Gate: 1-100 characters; trailing newline is not part of the subject.
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, gate is 1-100"
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
