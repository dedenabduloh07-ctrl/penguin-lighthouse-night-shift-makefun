"""Copy the committed penguin lighthouse picture to /output/entry.png.

The picture itself is a committed asset (penguin.jpg, 1024x1024); this
program only copies its bytes out, so every run is byte-identical.
"""

import os
import shutil

ASSET = "penguin.jpg"


def destination():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ASSET)
    with open(source, "rb") as handle:
        head = handle.read(2)
    if head != b"\xff\xd8":  # JPEG start-of-image marker
        raise SystemExit("penguin.jpg is not a JPEG")
    if os.path.getsize(source) > 1024 * 1024:
        raise SystemExit("penguin.jpg exceeds the 1 MiB gate")
    target = destination()
    staging = target + ".tmp"
    shutil.copyfile(source, staging)
    os.replace(staging, target)


if __name__ == "__main__":
    main()
