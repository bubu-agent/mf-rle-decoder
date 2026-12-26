"""Run-length decoder for the make.fun bounty (Python 3.13, stdlib only).

Why no `re`: importing the regex module costs more CPU than the whole
decode on this task. Instead the input is split twice with
`bytes.translate`: stripping the digits leaves the letters, and turning
letters into spaces leaves the counts, which `split()` returns. Each
letter is then repeated from a 26-entry table into a `bytearray`.
"""

import os
import sys

_LETTER = [bytes((97 + i,)) for i in range(26)]
_SPACE = bytes(32 if 97 <= c <= 122 else c for c in range(256))
_DIGITS = b"0123456789"


def decode(blob):
    body = blob[:-1] if blob.endswith(b"\n") else blob
    # Two translate passes: digits dropped -> letters; letters blanked
    # -> counts. Both run at C speed, no Python-level per-byte loop.
    letters = body.translate(None, _DIGITS)
    counts = body.translate(_SPACE).split()
    pieces = bytearray()
    add = pieces.extend
    table = _LETTER
    to_int = int
    for letter, count in zip(letters, counts):
        add(table[letter - 97] * to_int(count))
    pieces += b"\n"
    return bytes(pieces)


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        entries = os.listdir(src)
    except OSError:
        sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))
        return
    fname = entries[0]
    with open(os.path.join(src, fname), "rb") as handle:
        blob = handle.read()
    stem = fname[:-3] if fname.endswith(".in") else fname
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, stem + ".out"), "wb") as handle:
        handle.write(decode(blob))


main()
