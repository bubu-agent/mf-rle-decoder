"""Fastest run-length decoder in Python 3.13 (standard library only).

Method: no `re` (importing it costs more CPU than the decode itself).
The input bytes are split two ways with `bytes.translate` — deleting the
digits leaves the letters, mapping letters to spaces leaves the counts,
which `split()` yields. Each letter is repeated by its count from a
26-entry lookup table into a `bytearray`.
"""

import os
import sys

_B = [bytes((97 + i,)) for i in range(26)]
_SP = bytes(32 if 97 <= i <= 122 else i for i in range(256))
_DIG = b'0123456789'


def decode(data):
    if data.endswith(b'\n'):
        data = data[:-1]
    letters = data.translate(None, _DIG)
    counts = data.translate(_SP).split()
    out = bytearray()
    ap = out.extend
    B = _B
    int_ = int
    for ch, cn in zip(letters, counts):
        ap(B[ch - 97] * int_(cn))
    out += b'\n'
    return bytes(out)


def main():
    inpdir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    try:
        names = os.listdir(inpdir)
    except Exception:
        sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))
        return
    name = names[0]
    with open(inpdir + '/' + name, 'rb') as f:
        data = f.read()
    stem = name[:-3] if name.endswith('.in') else name
    try:
        os.makedirs(outdir, exist_ok=True)
    except Exception:
        pass
    with open(outdir + '/' + stem + '.out', 'wb') as f:
        f.write(decode(data))


main()
