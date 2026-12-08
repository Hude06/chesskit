"""parse_fen(fen: str) -> dict

Split a FEN into a dict: board (64 characters, rank 8 first, a to h, '.' for empty, piece letters as in FEN), turn ('w'/'b'), castling ('KQkq' subset or '-'), ep ('e3' or '-'), halfmove (int), fullmove (int).

Raise ValueError when there are not exactly 6 fields, a rank does not hold exactly 8 squares, there are not 8 ranks, a piece letter is unknown, or turn is not w/b.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def parse_fen(*args, **kwargs):
    # TODO(swarm task): implement parse_fen. Signature: parse_fen(fen: str) -> dict
    raise NotImplementedError("parse_fen is not implemented yet")
