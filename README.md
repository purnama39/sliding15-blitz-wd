# Sliding 15-Puzzle Blitz: Fastest Solver

Optimal solver for the 4x4 sliding 15-puzzle, built for the make.fun bounty
`u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012`.

## Algorithm

- **IDA*** (iterative-deepening A*) over single-tile slides, no repeated
  backtracking of the immediately reversed move.
- **Walking Distance (WD) heuristic**, precomputed by a BFS over the abstract
  4x4 walking-distance state space (24,964 states, built at startup in ~0.1s).
  The vertical and horizontal WD lower bounds sum to a lower bound on the total
  move count and dominate Manhattan Distance.
- Successor ordering by increasing f = g + h.

The solver is exact: it always returns the minimum number of moves.

## Usage

```
python3 main.py < board.txt
```

Input: 4 lines of 4 space-separated integers (0 = blank). Output: one integer,
the minimum number of slides to the goal

```
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 0
```

## License

MIT
