# Tiny checkers engine

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yingsha58-hue/tiny-checkers/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yingsha58-hue/tiny-checkers/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in Python, written from scratch for the
`tiny-checkers-01-run-20261201` bounty. `main.py` is the whole engine:
at most 4,096 bytes as committed, Python 3.13, standard library only.

## How it plays

- Bitboard move generation (forced captures, multi-jumps, crowning).
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (15,000 nodes per move; the first iteration is uncapped).
- Transposition table, killer moves, history heuristic, capture
  quiescence (the search continues through every forced capture).
- Evaluation: material (man 100, king 130), piece-square advancement
  and centralisation, and a trade bonus that favours trading when ahead.
- Deterministic: a fixed node budget, no clock, no randomness, so a
  scored replay reproduces the same moves.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`; the house answers with its
   own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

A position is 32 letters, one per dark square (a1 c1 e1 g1 b2 d2 ...
h8), then the side to move and the plies since the last capture. A
move is the squares its piece stands on in turn: `c3d4`, `a3c5e7`.

## Files

- `main.py` — the packed entrypoint (makefun-compress/v1 stub around an
  LZMA stream of the source), 3,380 bytes.
- `engine.py` — the readable source (not committed); `main.py` is
  produced from it with the kit's `makefun compress` command.
- `LICENSE` — MIT.
