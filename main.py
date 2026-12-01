"""GRAVITY'S DEBT — one-line game pitch for make.fun.

Writes the pitch line to /output/entry.txt (via MAKEFUN_OUTPUT_DIR).
Pure stdlib, deterministic: two runs write byte-identical files.
"""

import os

LINE = (
    "GRAVITY'S DEBT: repossess gravity from planets that stopped paying "
    "\u2014 evict a moon before its orbit forecloses on everyone below."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"pitch line must be 1-140 characters, got {len(LINE)}")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
