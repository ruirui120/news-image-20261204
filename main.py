#!/usr/bin/env python3
"""Publish the 4 December 2026 world-news collage.

The artwork lives next to this script as ``entry.png``.  Running this
script drops an exact copy of it into the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, so the judging harness can
pick the image up without caring where the repository was checked out.

Nothing here touches the network, and nothing is re-encoded or resized:
the bytes that go in are the bytes that come out.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def sha256_of(path: Path) -> str:
    """Hash a file in chunks so even a large image stays cheap."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 16), b""):
            digest.update(chunk)
    return digest.hexdigest()


def locate_artwork() -> Path:
    """Return the collage file that ships beside this script."""
    here = Path(__file__).resolve().parent
    artwork = here / "entry.png"
    if not artwork.is_file():
        raise SystemExit(f"artwork not found: {artwork}")
    return artwork


def target_directory() -> Path:
    """Read the output directory from the environment."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(raw)


def main() -> int:
    source = locate_artwork()
    out_dir = target_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    if sha256_of(source) != sha256_of(destination):
        raise SystemExit("copy mismatch: output differs from entry.png")
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
