"""perft(fen: str, depth: int) -> int

Count the leaf nodes of the legal-move tree to `depth` plies (https://www.chessprogramming.org/Perft). perft(fen, 0) is 1.

The tests use the standard perft positions; they must run within the check's time limit (300 s for all of them), so a plain recursive generator is fine but avoid copying the whole position needlessly.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""


def perft(*args, **kwargs):
    # TODO(swarm task): implement perft. Signature: perft(fen: str, depth: int) -> int
    raise NotImplementedError("perft is not implemented yet")
