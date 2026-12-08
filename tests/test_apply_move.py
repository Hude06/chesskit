"""Tests for chesskit.apply_move (protected: changes need the rules-change approvals)."""
CASES = [
    (['rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', 'e2e4'], 'rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1'),
    (['rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', 'g1f3'], 'rnbqkbnr/pppppppp/8/8/8/5N2/PPPPPPPP/RNBQKB1R b KQkq - 1 1'),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'e1g1'], 'r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R4RK1 b kq - 1 1'),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'e1c1'], 'r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/2KR3R b kq - 1 1'),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'a1b1'], 'r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/1R2K2R b Kkq - 1 1'),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'e5g6'], 'r3k2r/p1ppqpb1/bn2pnN1/3P4/1p2P3/2N2Q1p/PPPBBPPP/R3K2R b KQkq - 0 1'),
    (['rnbqkbnr/ppp1p1pp/8/3pPp2/8/8/PPPP1PPP/RNBQKBNR w KQkq f6 0 3', 'e5f6'], 'rnbqkbnr/ppp1p1pp/5P2/3p4/8/8/PPPP1PPP/RNBQKBNR b KQkq - 0 3'),
    (['8/1P4k1/8/8/8/8/6K1/8 w - - 0 1', 'b7b8r'], '1R6/6k1/8/8/8/8/6K1/8 b - - 0 1'),
    (['r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1', 'b7a8q'], 'ValueError'),
    (['r3k2r/8/8/8/8/8/8/R3K2R b KQkq - 3 10', 'a8a1'], '4k2r/8/8/8/8/8/8/r3K2R w Kk - 0 11'),
    (['r3k2r/8/8/8/8/8/8/R3K2R b KQkq - 3 10', 'e8f8'], 'r4k1r/8/8/8/8/8/8/R3K2R w KQ - 4 11'),
    (['rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', 'e2e5'], 'ValueError'),
    (['4k3/8/8/8/8/8/4r3/4K3 w - - 0 1', 'e1e2'], '4k3/8/8/8/8/8/4K3/8 b - - 0 1'),
    (['4k3/8/8/8/8/8/4r3/4K3 w - - 0 1', 'e1d1'], '4k3/8/8/8/8/8/4r3/3K4 b - - 1 1'),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'e1f1'], 'r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R4K1R b kq - 1 1'),
]
