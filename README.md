# maze-shortest-path-20261218-0102

Fastest Python maze shortest-path solver for the make.fun bounty
below. Reads the mazes in `/input/<id>.in` (one grid per maze, one
empty line between mazes) and writes one answer per maze to
`/output/<id>.out`: the number of moves in a shortest path from `S`
to `E`, or `-1` when `E` cannot be reached.

[![bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/stfu-onad/maze-shortest-path-20261218-0102/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/stfu-onad/maze-shortest-path-20261218-0102/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Bounty: [u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447 on make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

## How it works

The whole maze is translated to a binary string (`#` and newlines to
`0`, open cells to `1`) and parsed as one big integer, one bit per
cell, the newline bits acting as a wall column that stops wrap-around.
Breadth-first search then runs a level at a time as big-int shifts and
ANDs, from both ends at once, always expanding the smaller frontier —
so a shut-in side dies immediately. When the frontier stays tiny on a
large grid (long corridors, where each bitset level still sweeps the
whole integer), it falls back to a bidirectional queue search over a
wall-padded bytearray whose visited cells are overwritten in place.

## Correctness

Exact on the kit's three public examples, and on 1,131 fuzz mazes
(random walls at several densities, perfect mazes, pillar lattices,
serpentines, single row/column) checked against a naive BFS.

## Run

```sh
python3 -P -s main.py
# reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only, no network.

## License

MIT — see [LICENSE](LICENSE).
