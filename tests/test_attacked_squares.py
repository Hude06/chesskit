"""Tests for chesskit.attacked_squares (protected: changes need the rules-change approvals)."""
CASES = [
    (['rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', 'w'], ['a2', 'a3', 'b1', 'b2', 'b3', 'c1', 'c2', 'c3', 'd1', 'd2', 'd3', 'e1', 'e2', 'e3', 'f1', 'f2', 'f3', 'g1', 'g2', 'g3', 'h2', 'h3']),
    (['rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', 'b'], ['a6', 'a7', 'b6', 'b7', 'b8', 'c6', 'c7', 'c8', 'd6', 'd7', 'd8', 'e6', 'e7', 'e8', 'f6', 'f7', 'f8', 'g6', 'g7', 'g8', 'h6', 'h7']),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'w'], ['a2', 'a3', 'a4', 'a6', 'b1', 'b3', 'b5', 'c1', 'c3', 'c4', 'c6', 'd1', 'd2', 'd3', 'd5', 'd7', 'e1', 'e2', 'e3', 'e4', 'e6', 'f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'g1', 'g2', 'g3', 'g4', 'g5', 'g6', 'h2', 'h3', 'h5', 'h6']),
    (['r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1', 'b'], ['a3', 'a4', 'a7', 'a8', 'b4', 'b5', 'b6', 'b7', 'b8', 'c3', 'c4', 'c5', 'c6', 'c8', 'd3', 'd5', 'd6', 'd7', 'd8', 'e2', 'e4', 'e6', 'e7', 'e8', 'f5', 'f6', 'f7', 'f8', 'g2', 'g4', 'g6', 'g8', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8']),
    (['8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1', 'w'], ['a4', 'a6', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'c4', 'c6', 'd3', 'd4', 'e4', 'f3', 'f4', 'h3']),
    (['8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1', 'b'], ['b5', 'b6', 'c5', 'd5', 'd6', 'e3', 'e5', 'f5', 'g3', 'g4', 'g5', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8']),
    (['r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1', 'w'], ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'b1', 'b3', 'b5', 'b8', 'c1', 'c2', 'c3', 'c5', 'c6', 'd1', 'd2', 'd4', 'd5', 'd6', 'e1', 'e2', 'e3', 'e5', 'e7', 'f1', 'f2', 'f3', 'f5', 'f7', 'f8', 'g1', 'g2', 'g3', 'g4', 'g5', 'g8', 'h1', 'h2', 'h3', 'h4']),
    (['r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1', 'b'], ['a1', 'a2', 'a4', 'a5', 'a6', 'a7', 'b2', 'b3', 'b4', 'b6', 'b7', 'b8', 'c1', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'd3', 'd4', 'd5', 'd6', 'd7', 'd8', 'e3', 'e4', 'e6', 'e7', 'e8', 'f2', 'f3', 'f5', 'f6', 'f7', 'f8', 'g1', 'g4', 'g6', 'g8', 'h5', 'h6', 'h7']),
    (['rnbqkbnr/ppp1p1pp/8/3pPp2/8/8/PPPP1PPP/RNBQKBNR w KQkq f6 0 3', 'w'], ['a2', 'a3', 'a6', 'b1', 'b2', 'b3', 'b5', 'c1', 'c2', 'c3', 'c4', 'd1', 'd2', 'd3', 'd6', 'e1', 'e2', 'e3', 'f1', 'f2', 'f3', 'f6', 'g1', 'g2', 'g3', 'g4', 'h2', 'h3', 'h5']),
    (['rnbqkbnr/ppp1p1pp/8/3pPp2/8/8/PPPP1PPP/RNBQKBNR w KQkq f6 0 3', 'b'], ['a6', 'a7', 'b6', 'b7', 'b8', 'c4', 'c6', 'c7', 'c8', 'd5', 'd6', 'd7', 'd8', 'e4', 'e6', 'e7', 'e8', 'f5', 'f6', 'f7', 'f8', 'g4', 'g6', 'g7', 'g8', 'h6', 'h7']),
    (['4k3/8/8/8/8/8/4r3/4K3 w - - 0 1', 'w'], ['d1', 'd2', 'e2', 'f1', 'f2']),
    (['4k3/8/8/8/8/8/4r3/4K3 w - - 0 1', 'b'], ['a2', 'b2', 'c2', 'd2', 'd7', 'd8', 'e1', 'e3', 'e4', 'e5', 'e6', 'e7', 'e8', 'f2', 'f7', 'f8', 'g2', 'h2']),
]
