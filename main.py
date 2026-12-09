"""Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR when set). Standard library only, no
network, no model calls, fully deterministic.
"""

import os

LINE = "chore: small refactor across 214 files (left 2 untouched to keep the diff reviewable)"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and confirm the entry is exactly the intended line:
    # 85 bytes, pure ASCII, no trailing newline.
    with open(path, "rb") as f:
        data = f.read()
    assert data == LINE.encode("ascii"), "entry.txt does not match the intended line"
    assert len(data) == 85, "entry.txt is not 85 bytes"


if __name__ == "__main__":
    main()
