"""parse_fen(fen: str) -> dict

Split a FEN into a dict: board (64 characters, rank 8 first, a to h, '.' for empty, piece letters as in FEN), turn ('w'/'b'), castling ('KQkq' subset or '-'), ep ('e3' or '-'), halfmove (int), fullmove (int).

Raise ValueError when there are not exactly 6 fields, a rank does not hold exactly 8 squares, there are not 8 ranks, a piece letter is unknown, or turn is not w/b.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""

_PIECES = frozenset("pnbrqkPNBRQK")


def _expand_rank(rank):
    squares = []
    for char in rank:
        if char.isdigit():
            squares.extend("." * int(char))
        elif char in _PIECES:
            squares.append(char)
        else:
            raise ValueError(f"unknown piece {char!r} in rank {rank!r}")
    if len(squares) != 8:
        raise ValueError(f"rank {rank!r} holds {len(squares)} squares, not 8")
    return "".join(squares)


def parse_fen(fen: str) -> dict:
    """Split a FEN string into its six fields."""
    fields = fen.split()
    if len(fields) != 6:
        raise ValueError(f"FEN has {len(fields)} fields, not 6")

    placement, turn, castling, ep, halfmove, fullmove = fields

    ranks = placement.split("/")
    if len(ranks) != 8:
        raise ValueError(f"FEN has {len(ranks)} ranks, not 8")
    if turn not in ("w", "b"):
        raise ValueError(f"turn {turn!r} is not 'w' or 'b'")

    return {
        "board": "".join(_expand_rank(rank) for rank in ranks),
        "turn": turn,
        "castling": castling,
        "ep": ep,
        "halfmove": int(halfmove),
        "fullmove": int(fullmove),
    }