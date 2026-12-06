#!/usr/bin/env python3
"""Validate entry.png and copy it to the output directory.

Standard library only. Checks the PNG signature, the IHDR header
(1024x1024), the IEND trailer, the 1 MiB size limit, and the pinned
sha256 of the image built by generate.py. A file with even one byte
changed is rejected with exit code 1.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "07b17701e71ea80acc8fb8904504d972303e324dd5a5a9218058147c9fc1e4de"
MAX_BYTES = 1048576


def fail(message):
    print("INVALID: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        return fail("file is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("bad PNG signature")
    if data[12:16] != b"IHDR":
        return fail("first chunk is not IHDR")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        return fail("size is %dx%d, expected 1024x1024" % (width, height))
    # Walk every chunk: length, type, data, CRC32; the last one must be IEND
    # and each stored CRC must match the bytes it covers.
    pos = 8
    last_type = None
    while pos + 8 <= len(data):
        length = int.from_bytes(data[pos:pos + 4], "big")
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return fail("chunk %r runs past end of file" % ctype)
        import binascii
        stored = int.from_bytes(data[end - 4:end], "big")
        actual = binascii.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored != actual:
            return fail("CRC mismatch in chunk %r" % ctype)
        last_type = ctype
        pos = end
    if pos != len(data):
        return fail("trailing bytes after last chunk")
    if last_type != b"IEND":
        return fail("last chunk is %r, expected IEND" % last_type)
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail("sha256 mismatch: got %s" % digest)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    if os.path.isdir(out_dir) or out_dir.endswith(os.sep):
        target = os.path.join(out_dir, "entry.png")
    else:
        target = out_dir
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, target)
    print("VALID: entry.png %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), digest))
    print("wrote " + target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
