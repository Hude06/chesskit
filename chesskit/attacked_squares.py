"""attacked_squares(fen: str, color: str) -> list[str]

Every square attacked by at least one piece of `color` ('w' or 'b'), sorted with sorted().

Pawns attack only diagonally forward. Sliding pieces stop at the first piece in the way and attack that square whatever its colour. Pinned pieces still attack; the side to move does not matter.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def attacked_squares(*args, **kwargs):
    # TODO(swarm task): implement attacked_squares. Signature: attacked_squares(fen: str, color: str) -> list[str]
    raise NotImplementedError("attacked_squares is not implemented yet")
