"""Copy entry.png to the output directory and verify it byte-for-byte.

The program runs with the repository as its working directory. It copies
entry.png (which sits next to this file) to $MAKEFUN_OUTPUT_DIR/entry.png,
defaulting to /output/entry.png, then checks the copy's size and SHA-256
digest against the expected values. Exits 0 only if both checks pass.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SIZE = 419926
EXPECTED_SHA256 = "9cd3e734bbafb54e67ec895e878591a78a3ae43a31e0ec659cc4f28c20a65e4c"


def sha256_file(path: str) -> str:
    """Return the SHA-256 hex digest of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    if size != EXPECTED_SIZE:
        print(f"error: {dst} is {size} bytes, expected {EXPECTED_SIZE}",
              file=sys.stderr)
        return 1

    got = sha256_file(dst)
    if got != EXPECTED_SHA256:
        print(f"error: {dst} sha256 mismatch: got {got}, "
              f"expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1

    print(f"ok: {dst} ({size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
