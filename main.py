"""One-Star Reviews of Planet Earth — make.fun entry.

Writes the one-line 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3 standard library only. Deterministic: the same bytes are
written on every run. The output is validated (UTF-8, 1-159 chars,
single line, not only whitespace) and verified by size and SHA-256
before the program exits successfully.
"""

import hashlib
import os
import sys

ENTRY = (
    "One star: the sun is a heater with no off switch, the sea is 97% "
    "undrinkable, and the instruction manual \u2014 evolution \u2014 is "
    "4.5 billion pages long."
)


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    # Gate validation, mirroring the competition gate: UTF-8 text of
    # 1 to 159 characters, not only whitespace, a single line.
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        fail(f"entry is not valid UTF-8: {exc}")
    if not 1 <= len(ENTRY) <= 159:
        fail(f"entry is {len(ENTRY)} chars, outside the 1-159 gate")
    if not ENTRY.strip():
        fail("entry is only whitespace")
    if ENTRY != ENTRY.strip():
        fail("entry has leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        fail("entry must be a single line")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(data)

    # Verify the copy on disk: size and SHA-256 must match exactly.
    with open(output_path, "rb") as handle:
        written = handle.read()
    if len(written) != len(data):
        fail(f"size mismatch: wrote {len(written)} bytes, expected {len(data)}")
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        fail("SHA-256 mismatch between entry and written file")

    # Cross-check against the shipped entry.txt: the program and the
    # repository must agree on the entry text; fail loudly on drift.
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as handle:
            shipped_data = handle.read()
        if shipped_data != data:
            fail("shipped entry.txt differs from the embedded entry")

    print(f"Wrote {output_path} ({len(ENTRY)} chars, {len(data)} bytes)")


if __name__ == "__main__":
    main()
