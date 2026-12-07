
from src.Chess_Engine import *


def test_legal_moves_default_board():
    " Test the default board"
    board = Board_State()
    engine = Chess_Engine()
    moves = engine.get_legal_moves(board)

    exp_reg_moves = [((x,6),(x,5)) for x in range(0,8)] + [((x,6),(x,4)) for x in range(0,8)] +\
    [((1,7),(0,5)),((1,7),(2,5)),((6,7),(5,5)),((6,7),(7,5))]

    # only regular moves are expected so no castle, en passant or promotion moves
    assert set(moves) == set((REGULAR_MOVE,move) for move in exp_reg_moves)

    board = Board_State()
    board.turn = BLACK
    engine = Chess_Engine()

    moves = engine.get_legal_moves(board)
    exp_reg_moves = [((x,1),(x,2)) for x in range(0,8)] + [((x,1),(x,3)) for x in range(0,8)] +\
    [((1,0),(0,2)),((1,0),(2,2)),((6,0),(5,2)),((6,0),(7,2))]

    assert set(moves) == set((REGULAR_MOVE,move) for move in exp_reg_moves)

def test_legal_moves_pins():
    " test for any pins "
    # test White
    board =  Board_State()
    engine =  Chess_Engine()
    board.empty_board()
    board.put_piece((7,7),B_BISHOP)
    board.put_piece((0,0),W_KING)
    board.put_piece((1,1),W_ROOK)
    # the king is not on its starting square so it must have moved
    board.white_king_moved = True
    moves = engine.get_legal_moves(board)
    exp_reg_moves = [((0,0),(0,1)), ((0,0),(1,0))]

    assert set(moves) == set((REGULAR_MOVE,move) for move in exp_reg_moves)
    # test Black
    board =  Board_State()
    engine =  Chess_Engine()
    board.turn = BLACK
    board.empty_board()
    board.put_piece((7,7),W_BISHOP)
    board.put_piece((0,0),B_KING)
    board.put_piece((1,1),B_ROOK)
    # the king is not on its starting square so it must have moved
    board.black_king_moved = True
    moves = engine.get_legal_moves(board)
    exp_reg_moves = [((0,0),(0,1)), ((0,0),(1,0))]

    assert set(moves) == set((REGULAR_MOVE,move) for move in exp_reg_moves)


if __name__ == "__main__":
    test_legal_moves_default_board()
    test_legal_moves_pins()
