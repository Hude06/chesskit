"""Tests for chesskit.to_fen (protected: changes need the rules-change approvals)."""
CASES = [
    ([{'board': 'rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR', 'turn': 'w', 'castling': 'KQkq', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'),
    ([{'board': 'r...k..rp.ppqpb.bn..pnp....PN....p..P.....N..Q.pPPPBBPPPR...K..R', 'turn': 'w', 'castling': 'KQkq', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], 'r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1'),
    ([{'board': '..........p........p....KP.....r.R...p.k............P.P.........', 'turn': 'w', 'castling': '-', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], '8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1'),
    ([{'board': 'r...k..rPppp.ppp.b...nbNnP......BBP.P...q....N..Pp.P..PPR..Q.RK.', 'turn': 'w', 'castling': 'kq', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], 'r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1'),
    ([{'board': 'rnbq.k.rpp.Pbppp..p...............B.............PPP.NnPPRNBQK..R', 'turn': 'w', 'castling': 'KQ', 'ep': '-', 'halfmove': 1, 'fullmove': 8}], 'rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8'),
    ([{'board': 'rnb.kbnrpppp.ppp............p.........Pq.....P..PPPPP..PRNBQKBNR', 'turn': 'w', 'castling': 'KQkq', 'ep': '-', 'halfmove': 1, 'fullmove': 3}], 'rnb1kbnr/pppp1ppp/8/4p3/6Pq/5P2/PPPPP2P/RNBQKBNR w KQkq - 1 3'),
    ([{'board': '.......k.....Q........K.........................................', 'turn': 'b', 'castling': '-', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], '7k/5Q2/6K1/8/8/8/8/8 b - - 0 1'),
    ([{'board': 'rnbqkbnrppp.p.pp...........pPp..................PPPP.PPPRNBQKBNR', 'turn': 'w', 'castling': 'KQkq', 'ep': 'f6', 'halfmove': 0, 'fullmove': 3}], 'rnbqkbnr/ppp1p1pp/8/3pPp2/8/8/PPPP1PPP/RNBQKBNR w KQkq f6 0 3'),
    ([{'board': '.........P....k.......................................K.........', 'turn': 'w', 'castling': '-', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], '8/1P4k1/8/8/8/8/6K1/8 w - - 0 1'),
    ([{'board': '....k...................................................R...K..R', 'turn': 'w', 'castling': 'KQ', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], '4k3/8/8/8/8/8/8/R3K2R w KQ - 0 1'),
    ([{'board': '....k.....................................N...N.............K...', 'turn': 'w', 'castling': '-', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], '4k3/8/8/8/8/2N3N1/8/4K3 w - - 0 1'),
    ([{'board': '....k...............................................r.......K...', 'turn': 'w', 'castling': '-', 'ep': '-', 'halfmove': 0, 'fullmove': 1}], '4k3/8/8/8/8/8/4r3/4K3 w - - 0 1'),
]
