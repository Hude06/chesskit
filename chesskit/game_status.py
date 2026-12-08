"""game_status(fen: str) -> str

'checkmate' if the side to move is in check with no legal move, 'stalemate' if it is not in check and has no legal move, else 'ongoing'. Draw rules (50 moves, repetition, insufficient material) are ignored.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def game_status(*args, **kwargs):
    # TODO(swarm task): implement game_status. Signature: game_status(fen: str) -> str
    raise NotImplementedError("game_status is not implemented yet")
