#!/usr/bin/env python3
"""news-image-20261205 entrypoint (standard library only).

Copies the pre-rendered front page from assets/entry.png to the output
directory after checking it is a whole, in-limits PNG. No network, no
clock reads, no Pillow: running it twice writes byte-identical output.
"""
import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1048576
LIMIT_PX = 1024


class EntryProblem(Exception):
    pass


def read_asset():
    base = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base, "assets", "entry.png")
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        raise EntryProblem("cannot read assets/entry.png: %s" % exc)


def check_png(data):
    if len(data) > LIMIT_BYTES:
        raise EntryProblem("entry.png is %d bytes, over 1 MiB" % len(data))
    if data[:8] != PNG_MAGIC:
        raise EntryProblem("entry.png is not a PNG (bad magic bytes)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise EntryProblem("entry.png has no IHDR chunk")
    if data[-8:-4] != b"IEND":
        raise EntryProblem("entry.png is truncated (no IEND chunk)")
    width, height = struct.unpack(">II", data[16:24])
    if width < 1 or height < 1:
        raise EntryProblem("entry.png has a zero dimension")
    if width > LIMIT_PX or height > LIMIT_PX:
        raise EntryProblem(
            "entry.png is %dx%d, over 1024x1024" % (width, height))
    return width, height


def write_output(data):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    return target


def run():
    data = read_asset()
    width, height = check_png(data)
    target = write_output(data)
    sys.stdout.write("wrote %s (%dx%d, %d bytes)\n"
                     % (target, width, height, len(data)))


if __name__ == "__main__":
    try:
        run()
    except EntryProblem as exc:
        sys.stderr.write("entry error: %s\n" % exc)
        raise SystemExit(1)
