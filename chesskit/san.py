"""san(fen: str, move: str) -> str

Standard Algebraic Notation for the legal UCI `move` in `fen`: piece letter (none for pawns), file/rank disambiguation only when needed (file first, then rank, then both), 'x' for captures, '=Q' for promotions, 'O-O' / 'O-O-O' for castling, then '+' for check or '#' for checkmate.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def san(*args, **kwargs):
    # TODO(swarm task): implement san. Signature: san(fen: str, move: str) -> str
    raise NotImplementedError("san is not implemented yet")
