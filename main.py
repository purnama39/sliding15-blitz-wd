#!/usr/bin/env python3
"""Sliding 15-puzzle optimal solver: IDA* with the Walking Distance heuristic.

Reads 4 lines of 4 space-separated integers (0 = blank) per case from stdin
and prints the minimum number of single-tile slides to the goal
1 2 3 4 / 5 6 7 8 / 9 10 11 12 / 13 14 15 0 for each case.
"""
import sys
from collections import deque


def build_wd_table():
    """BFS over walking-distance states for a 4x4 board.

    State: 4x4 matrix m where m[v*4+u] = number of tiles whose goal row is v
    currently in row u (blank excluded), plus the blank's row.
    Returns dict: (matrix flattened tuple, blank_row) -> min vertical moves.
    """
    start = [0] * 16
    for v in range(3):
        start[v * 4 + v] = 4
    start[15] = 3  # blank's goal row holds only 3 real tiles
    start_key = tuple(start)
    dist = {(start_key, 3): 0}
    dq = deque([(list(start), 3)])
    while dq:
        m, br = dq.popleft()
        d = dist[(tuple(m), br)]
        for dr in (-1, 1):
            nr = br + dr
            if 0 <= nr < 4:
                for v in range(4):
                    if m[v * 4 + nr] > 0:
                        nm = list(m)
                        nm[v * 4 + nr] -= 1
                        nm[v * 4 + br] += 1
                        k = (tuple(nm), nr)
                        if k not in dist:
                            dist[k] = d + 1
                            dq.append((nm, nr))
    return dist


WD = build_wd_table()

# goal position of each tile (0 = blank, excluded)
GOAL = [0] * 16
for i in range(1, 16):
    GOAL[i] = i - 1

GOAL_BOARD = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0]

NEIGH = (
    (1, 4), (0, 2, 5), (1, 3, 6), (2, 7),
    (0, 5, 8), (1, 4, 6, 9), (2, 5, 7, 10), (3, 6, 11),
    (4, 9, 12), (5, 8, 10, 13), (6, 9, 11, 14), (7, 10, 15),
    (8, 13), (9, 12, 14), (10, 13, 15), (11, 14),
)


def solve(board):
    """board: list of 16 ints, 0 = blank. Returns optimal move count."""
    if board == GOAL_BOARD:
        return 0
    bi = board.index(0)
    brow, bcol = bi // 4, bi % 4

    # vertical pattern: mv[v*4+u] = count of tiles with goal row v in row u
    # horizontal pattern: mh likewise with columns
    mv = [0] * 16
    mh = [0] * 16
    for pos, t in enumerate(board):
        if t == 0:
            continue
        gr, gc = GOAL[t] // 4, GOAL[t] % 4
        r, c = pos // 4, pos % 4
        mv[gr * 4 + r] += 1
        mh[gc * 4 + c] += 1

    def h_of(mv_, mh_, br_, bc_):
        return WD[(tuple(mv_), br_)] + WD[(tuple(mh_), bc_)]

    bound = h_of(mv, mh, brow, bcol)

    sys.setrecursionlimit(100000)
    found = [0]

    def dfs(b, mv_, mh_, br_, bc_, g, bound_, prev):
        h = h_of(mv_, mh_, br_, bc_)
        f = g + h
        if f > bound_:
            return f
        if h == 0:
            found[0] = g
            return -1
        best = 10 ** 9
        cands = []
        for n in NEIGH[b]:
            if n == prev:
                continue
            t = board[n]
            nr, nc = n // 4, n % 4
            gr, gc = GOAL[t] // 4, GOAL[t] % 4
            m2 = list(mv_)
            m2[gr * 4 + nr] -= 1
            m2[gr * 4 + br_] += 1
            mh2 = list(mh_)
            mh2[gc * 4 + nc] -= 1
            mh2[gc * 4 + bc_] += 1
            hh = WD[(tuple(m2), nr)] + WD[(tuple(mh2), nc)]
            cands.append((g + 1 + hh, n, t, m2, mh2, nr, nc))
        cands.sort(key=lambda x: x[0])
        for f2, n, t, m2, mh2, nr, nc in cands:
            if f2 > bound_:
                if f2 < best:
                    best = f2
                continue
            board[b], board[n] = t, 0
            r = dfs(n, m2, mh2, nr, nc, g + 1, bound_, b)
            board[n], board[b] = t, 0
            if r == -1:
                return -1
            if r < best:
                best = r
        return best

    while True:
        r = dfs(bi, mv, mh, brow, bcol, 0, bound, -1)
        if r == -1:
            return found[0]
        if r >= 10 ** 9:
            return -1
        bound = r


def main():
    nums = [int(x) for x in sys.stdin.read().split()]
    out = []
    for i in range(0, len(nums) - 15, 16):
        out.append(str(solve(nums[i:i + 16])))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
