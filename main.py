#!/usr/bin/env python3
"""Write the one-line umbrella excuse for the make.fun bounty.

The umbrella speaks for itself: the rain knew its real name, Gerald,
while its owner only ever called it "the black one by the door" and
used it for undignified errands like fishing keys out of drains.
So it ran off with the storm.
"""

import os
import pathlib

ENTRY = (
    "I didn't vanish — after nine years as 'the black one by the door,' "
    "the rain called me Gerald, so I ran off with the storm that knew "
    "my name and never used me to fish keys from drains."
)


def main() -> None:
    assert 0 < len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    assert "http" not in ENTRY.lower()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
