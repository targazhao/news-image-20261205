"""Entry for make.fun 'Sum up 5 December's world news in one image'.

Writes the pre-made summary image to /output/entry.png.
Deterministic: same input bytes, same output bytes, no network,
no clock, no randomness.

After copying, the output is verified: it must exist and be
byte-for-byte identical to the source image (same size and hash).
A mismatch fails loudly instead of shipping a corrupt image.
"""

import hashlib
import os
import shutil
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_SRC = os.path.join(_HERE, "entry.png")
_DST = "/output/entry.png"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(_SRC, _DST)
    if not os.path.exists(_DST):
        print("error: output was not written", file=sys.stderr)
        sys.exit(1)
    if os.path.getsize(_DST) != os.path.getsize(_SRC):
        print("error: output size differs from source", file=sys.stderr)
        sys.exit(1)
    if _sha256(_DST) != _sha256(_SRC):
        print("error: output hash differs from source", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
