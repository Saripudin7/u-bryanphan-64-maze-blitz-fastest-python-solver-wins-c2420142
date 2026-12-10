# SPDX-License-Identifier: MIT
"""64-Maze Blitz: fastest exact shortest-path solver for batches of mazes.

Reads one test batch (T mazes) and writes one shortest-path length per
maze (or -1 when the exit cannot be reached). File mode is the graded
one: the single ``*.in`` file found in ``/input`` is read and the answers
are written to ``/output/<id>.out``. With no ``/input`` file present the
program falls back to reading stdin and writing stdout, so the listing's
sample check works too.

Method: bidirectional breadth-first search over a flat grid padded with
a one-cell wall border, so neighbour indices never need bounds checks.
Each side expands level by level and always expands the smaller
frontier first; a meeting of the two searches yields a candidate length
and the search stops once no shorter path can still appear. Distances
are kept in plain int lists and the visited marks in the same lists
(-1 = unvisited), which keeps the per-cell work to a few integer
operations -- the thing that decides the ranking on this bounty.
"""

import os
import sys

WALL = 35  # ord('#')
INF = 1 << 30


def shortest(grid, w, start, goal):
    """Shortest 4-directional path length from start to goal, or -1."""
    n = len(grid)
    dist_s = [-1] * n
    dist_t = [-1] * n
    dist_s[start] = 0
    dist_t[goal] = 0
    front_s = [start]
    front_t = [goal]
    d_s = 0
    d_t = 0
    best = INF
    # The four neighbours are written out one by one instead of looping
    # over an offsets tuple: the per-cell loop is the hot spot, and the
    # tuple iterator + index arithmetic cost more than the extra lines.
    while front_s and front_t:
        if len(front_s) <= len(front_t):
            d_s += 1
            if d_s + d_t >= best:
                break
            nxt = []
            append = nxt.append
            for u in front_s:
                v = u - 1
                if grid[v] != WALL and dist_s[v] < 0:
                    if dist_t[v] >= 0:
                        cand = d_s + dist_t[v]
                        if cand < best:
                            best = cand
                    dist_s[v] = d_s
                    append(v)
                v = u + 1
                if grid[v] != WALL and dist_s[v] < 0:
                    if dist_t[v] >= 0:
                        cand = d_s + dist_t[v]
                        if cand < best:
                            best = cand
                    dist_s[v] = d_s
                    append(v)
                v = u - w
                if grid[v] != WALL and dist_s[v] < 0:
                    if dist_t[v] >= 0:
                        cand = d_s + dist_t[v]
                        if cand < best:
                            best = cand
                    dist_s[v] = d_s
                    append(v)
                v = u + w
                if grid[v] != WALL and dist_s[v] < 0:
                    if dist_t[v] >= 0:
                        cand = d_s + dist_t[v]
                        if cand < best:
                            best = cand
                    dist_s[v] = d_s
                    append(v)
            front_s = nxt
        else:
            d_t += 1
            if d_s + d_t >= best:
                break
            nxt = []
            append = nxt.append
            for u in front_t:
                v = u - 1
                if grid[v] != WALL and dist_t[v] < 0:
                    if dist_s[v] >= 0:
                        cand = d_t + dist_s[v]
                        if cand < best:
                            best = cand
                    dist_t[v] = d_t
                    append(v)
                v = u + 1
                if grid[v] != WALL and dist_t[v] < 0:
                    if dist_s[v] >= 0:
                        cand = d_t + dist_s[v]
                        if cand < best:
                            best = cand
                    dist_t[v] = d_t
                    append(v)
                v = u - w
                if grid[v] != WALL and dist_t[v] < 0:
                    if dist_s[v] >= 0:
                        cand = d_t + dist_s[v]
                        if cand < best:
                            best = cand
                    dist_t[v] = d_t
                    append(v)
                v = u + w
                if grid[v] != WALL and dist_t[v] < 0:
                    if dist_s[v] >= 0:
                        cand = d_t + dist_s[v]
                        if cand < best:
                            best = cand
                    dist_t[v] = d_t
                    append(v)
            front_t = nxt
    return best if best != INF else -1


def solve(data):
    """Solve one whole input batch; return the answer text."""
    toks = data.split()
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        rows = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        w = cols + 2
        # Flat grid with a wall border: '#' * w, then each row wrapped
        # in '#', then '#' * w. Neighbours of any inner cell stay inside.
        grid = bytearray(b"#" * w)
        for _ in range(rows):
            grid += b"#"
            grid += toks[pos]
            grid += b"#"
            pos += 1
        grid += b"#" * w
        start = grid.find(b"S")
        goal = grid.find(b"E")
        out.append(str(shortest(grid, w, start, goal)))
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) == 3:
        in_path, out_path = argv[1], argv[2]
    elif os.path.isdir("/input"):
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
        if len(names) == 1:
            in_path = os.path.join("/input", names[0])
            os.makedirs("/output", exist_ok=True)
            out_path = os.path.join(
                "/output", names[0][:-3] + ".out"
            )
        else:
            in_path = out_path = None
    else:
        in_path = out_path = None

    if in_path is None:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve(data))
        return

    with open(in_path, "rb") as fh:
        data = fh.read()
    with open(out_path, "w", encoding="ascii") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main(sys.argv)
