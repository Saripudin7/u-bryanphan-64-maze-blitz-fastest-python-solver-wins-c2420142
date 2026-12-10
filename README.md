# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Saripudin7/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Saripudin7/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An entry for the [make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## The entry

`main.py` is an exact shortest-path solver for batches of up to 64 grid
mazes. For each maze it prints the fewest 4-directional steps from `S`
to `E`, or `-1` when the exit cannot be reached.

## How it works

Bidirectional breadth-first search over a flat grid padded with a
one-cell wall border, so neighbour indices never need bounds checks.
Each side expands level by level and always expands the smaller
frontier first; a meeting of the two searches yields a candidate length
and the search stops once no shorter path can still appear. Distances
live in plain int lists (`-1` = unvisited), which keeps the per-cell
work to a few integer operations — the thing that decides the ranking
on a fastest-solver bounty.

The search is exact: it agrees with a plain one-directional BFS on
4,000 random small mazes and 360 larger random, corridor and pocket
mazes, and it passes all three public examples byte-for-byte.

## Run it

In grading the program reads the single `*.in` file in `/input` and
writes the answers to `/output/<id>.out`:

```sh
python3 main.py
```

For local testing it also takes explicit paths, and with neither
`/input` nor arguments it reads stdin and writes stdout (so the
listing's sample check works):

```sh
python3 main.py input.in output.out
python3 main.py < sample.txt
```

## License

MIT — see [LICENSE](LICENSE).
