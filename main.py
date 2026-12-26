"""Entry for: One Image: Grandpa Napping Through His Own Birthday Surprise.

Copies the shipped 1024x1024 image to /output/entry.png.
The image itself is a real binary file in this repository (entry.jpg);
the gate accepts a whole PNG or JPEG at that path.
"""

import os
import shutil


MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap


def find_source(here):
    """Locate the shipped image next to this script, whatever the cwd."""
    for name in ("entry.jpg", "entry.png"):
        candidate = os.path.join(here, name)
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("no entry image shipped beside main.py")


def check_image(path):
    """Refuse to ship anything the gate would reject on size or format."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry image is {size} bytes, outside the gate")
    with open(path, "rb") as fh:
        magic = fh.read(8)
    is_jpeg = magic[:3] == b"\xff\xd8\xff"
    is_png = magic == b"\x89PNG\r\n\x1a\n"
    if not (is_jpeg or is_png):
        raise ValueError("entry image is neither a whole JPEG nor a PNG")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = find_source(here)
    check_image(source)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Write via a temp file in the same directory so a reader never
    # sees a half-copied image, then swap it into place.
    tmp = dest + ".tmp"
    shutil.copyfile(source, tmp)
    os.replace(tmp, dest)
    check_image(dest)


if __name__ == "__main__":
    main()
