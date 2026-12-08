"""Tests for chesskit.knight_moves (protected: changes need the rules-change approvals)."""
CASES = [
    (['a1'], ['b3', 'c2']),
    (['b1'], ['a3', 'c3', 'd2']),
    (['g1'], ['e2', 'f3', 'h3']),
    (['d4'], ['b3', 'b5', 'c2', 'c6', 'e2', 'e6', 'f3', 'f5']),
    (['h8'], ['f7', 'g6']),
    (['e5'], ['c4', 'c6', 'd3', 'd7', 'f3', 'f7', 'g4', 'g6']),
    (['a8'], ['b6', 'c7']),
    (['h2'], ['f1', 'f3', 'g4']),
]
