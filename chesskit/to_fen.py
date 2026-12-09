"""to_fen(position: dict) -> str

The inverse of parse_fen: build the FEN string from the dict, compressing runs of empty squares into digits.

A position is a FEN string (https://www.chessprogramming.org/Forsyth-Edwards_Notation). Squares are named a1..h8; moves are UCI strings like e2e4, e1g1 (castling) or e7e8q (promotion, lowercase piece).
"""

_RANK = 8


def _compress_rank(rank):
    out = []
    empty = 0
    for char in rank:
        if char == ".":
            empty += 1
        else:
            if empty:
                out.append(str(empty))
                empty = 0
            out.append(char)
    if empty:
        out.append(str(empty))
    return "".join(out)


def to_fen(position: dict) -> str:
    """Build the FEN string for a position dict."""
    board = position["board"]
    placement = "/".join(
        _compress_rank(board[start:start + _RANK])
        for start in range(0, len(board), _RANK)
    )
    return " ".join([
        placement,
        position["turn"],
        position["castling"],
        position["ep"],
        str(position["halfmove"]),
        str(position["fullmove"]),
    ])