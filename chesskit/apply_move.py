"""apply_move(fen: str, move: str) -> str

Play the UCI `move` and return the new FEN. Updates castling rights (king or rook moved, rook captured), writes the en-passant square after every two-square pawn push (even if no capture is possible), resets halfmove on pawn moves and captures, and increments fullmove after Black moves.

Raise ValueError if the move is not legal.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def apply_move(*args, **kwargs):
    # TODO(swarm task): implement apply_move. Signature: apply_move(fen: str, move: str) -> str
    raise NotImplementedError("apply_move is not implemented yet")
