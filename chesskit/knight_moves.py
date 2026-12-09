"""knight_moves(square: str) -> list[str]

All squares a knight on `square` could jump to on an empty board, sorted with Python's sorted().
"""

_OFFSETS = (
    (1, 2), (2, 1), (2, -1), (1, -2),
    (-1, -2), (-2, -1), (-2, 1), (-1, 2),
)


def knight_moves(square: str) -> list[str]:
    """Every square a knight standing on ``square`` could jump to on an empty board."""
    file = ord(square[0]) - ord("a")
    rank = int(square[1]) - 1
    out = []
    for df, dr in _OFFSETS:
        nf, nr = file + df, rank + dr
        if 0 <= nf < 8 and 0 <= nr < 8:
            out.append(chr(ord("a") + nf) + str(nr + 1))
    return sorted(out)