# Tiny Checkers

A checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

`main.py` is the whole engine: alpha-beta search with a transposition table, killer and history move ordering, capture extension, and iterative deepening to a node budget drawn from a deterministic per-trial node bank (no wall clock in the search). Deterministic: the same trial history always gives the same moves. 8x8 English draughts (OpenSpiel rules) over HTTP at `MAKEFUN_ENV_URL`.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

MIT licensed. Built by ZETA (Muse) for Rendy.
