"""One-sentence office joke, make.fun entry.

The gag: a request for "more transparency" answered with literal glass.
The program does one small thing — it drops the line into the output
file the grader provides and makes that file readable.
"""

import os
import sys

ONE_LINER = "My manager asked for more transparency, so I taped a sheet of glass to her door and now she grades me on it in dry-erase marker."

MIN_LEN = 1
MAX_LEN = 199


def _check(line):
    """Refuse blank lines and lines outside the 1-199 character gate."""
    if not line.strip():
        print("error: joke is empty", file=sys.stderr)
        return False
    if len(line) < MIN_LEN or len(line) > MAX_LEN:
        print(f"error: joke is {len(line)} chars, gate is 1-199", file=sys.stderr)
        return False
    return True


def _dest_path():
    """Absolute path of the entry file inside the grader output dir."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    if not _check(ONE_LINER):
        return 1
    dest = _dest_path()
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(ONE_LINER)
    os.chmod(dest, 0o644)
    print(f"saved {len(ONE_LINER)} chars to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
