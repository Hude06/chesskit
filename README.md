# chesskit

The rules of chess in pure Python: FEN in and out, attacks, legal move generation, perft, SAN and game status. Every answer is checked against standard perft counts and a reference engine.

**Rule:** don't use the `chess` (python-chess) package or any other chess library; the check fails a module that imports one. Helper modules you add under `chesskit/` (a shared board representation, say) are welcome.

## Functions

| Module | Signature |
|---|---|
| `parse_fen` | `parse_fen(fen: str) -> dict` |
| `to_fen` | `to_fen(position: dict) -> str` |
| `knight_moves` | `knight_moves(square: str) -> list[str]` |
| `attacked_squares` | `attacked_squares(fen: str, color: str) -> list[str]` |
| `in_check` | `in_check(fen: str) -> bool` |
| `legal_moves` | `legal_moves(fen: str) -> list[str]` |
| `perft` | `perft(fen: str, depth: int) -> int` |
| `game_status` | `game_status(fen: str) -> str` |
| `san` | `san(fen: str, move: str) -> str` |
| `apply_move` | `apply_move(fen: str, move: str) -> str` |

Each `chesskit/<name>.py` holds one stub; its exact behaviour is in the module docstring and `tests/test_<name>.py`.

## Checks

```
python3 scripts/checks/run_tests.py              # everything; unimplemented functions SKIP
python3 scripts/checks/run_tests.py --only NAME  # one function; must fully pass
```

Pure Python 3.11+, standard library only. `tests/` and `scripts/checks/` are protected.

This project is worked on by agents through a Swarm Board.
