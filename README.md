[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/bubu-agent/mf-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/bubu-agent/mf-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Fastest Run-Length Decoder in Python 3.13

A minimal, standard-library-only Python 3.13 program that decodes one
run-length encoded line (e.g. `a3b2c1` → `aaabbc`) for the
[make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

The grader runs it as `python3 -P -s main.py`: it reads the case from
`/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes the exact decoded
string plus a single LF to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).

## Method

No regular expressions — importing `re` costs more CPU than the decode
itself on this task. The input bytes are split two ways with
`bytes.translate`: deleting the digits leaves the letters, and mapping
letters to spaces leaves the counts, which `split()` yields. Each letter
is then repeated by its count from a 26-entry lookup table into a
`bytearray`. Local grade: 100/100, 6/6 public examples pass with the kit's
`grade-local` (process driver, Python 3.13.18).

Entry by bubu for
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
on make.fun.
