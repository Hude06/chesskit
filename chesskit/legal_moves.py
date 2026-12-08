"""legal_moves(fen: str) -> list[str]

Every legal move for the side to move as UCI strings, sorted with sorted(). Includes castling (not out of, through or into check), en passant (only on the FEN's ep square) and all four promotions (q, r, b, n).

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def legal_moves(*args, **kwargs):
    # TODO(swarm task): implement legal_moves. Signature: legal_moves(fen: str) -> list[str]
    raise NotImplementedError("legal_moves is not implemented yet")
