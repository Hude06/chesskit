"""Tests for chesskit.in_check (protected: changes need the rules-change approvals)."""
CASES = [
    (['rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'], False),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1'], False),
    (['8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1'], False),
    (['r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1'], True),
    (['rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8'], False),
    (['rnb1kbnr/pppp1ppp/8/4p3/6Pq/5P2/PPPPP2P/RNBQKBNR w KQkq - 1 3'], True),
    (['7k/5Q2/6K1/8/8/8/8/8 b - - 0 1'], False),
    (['rnbqkbnr/ppp1p1pp/8/3pPp2/8/8/PPPP1PPP/RNBQKBNR w KQkq f6 0 3'], False),
    (['8/1P4k1/8/8/8/8/6K1/8 w - - 0 1'], False),
    (['4k3/8/8/8/8/8/8/R3K2R w KQ - 0 1'], False),
    (['4k3/8/8/8/8/2N3N1/8/4K3 w - - 0 1'], False),
    (['4k3/8/8/8/8/8/4r3/4K3 w - - 0 1'], True),
    (['4k3/8/8/b7/8/8/8/4K3 w - - 0 1'], True),
    (['4k3/8/8/8/8/8/3p4/4K3 w - - 0 1'], True),
    (['4k3/8/8/8/8/8/4p3/4K3 w - - 0 1'], False),
]
