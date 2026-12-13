"""One Image: The Cat Is Innocent.

Writes the entry picture (1024x1024 PNG, under 1 MiB) to
/output/entry.png (or $MAKEFUN_OUTPUT/entry.png): a composed ginger
cat sitting perfectly still beside a spilled flour sack, flour on its
nose and paw, with a pawprint trail leading straight to it.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"entry.png {os.path.getsize(dst)} bytes")


if __name__ == "__main__":
    main()
