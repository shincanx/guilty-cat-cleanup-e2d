"""Caught Cleaning Up.

One image: an orange cat caught vacuuming up the coffee it just spilled,
tipped mug beside it, coffee paw prints everywhere, guilty grin aimed
straight at the viewer. The artwork ships in this repository as
entry.png; this program copies it to the output directory.
"""

import os
import shutil


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError("entry.png is not a PNG file")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Copy via a temp name so a half-written image is never graded.
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    shutil.copyfile(source, tmp)
    os.replace(tmp, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
