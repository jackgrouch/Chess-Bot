
from src.Chess_Engine import *


def legal_moves_test1():
    " Test the default board"
    board = Board_State()
    engine = Chess_Engine()
    reg_moves,castle_moves,en_passant_moves,promotion_moves = engine.get_legal_moves(board)
    
    exp_reg_moves = [((x,6),(x,5)) for x in range(0,8)] + [((x,6),(x,4)) for x in range(0,8)] +\
    [((1,7),(0,5)),((1,7),(2,5)),((6,7),(5,5)),((6,7),(7,5))]
    
    assert set(exp_reg_moves) == set(reg_moves)
    assert set(castle_moves) == set([])
    assert set(en_passant_moves) == set([])
    assert set(promotion_moves) == set([])
    
    board = Board_State()
    board.turn = BLACK
    engine = Chess_Engine()
    
    reg_moves,castle_moves,en_passant_moves,promotion_moves = engine.get_legal_moves(board)
    exp_reg_moves = [((x,1),(x,2)) for x in range(0,8)] + [((x,1),(x,3)) for x in range(0,8)] +\
    [((1,0),(0,2)),((1,0),(2,2)),((6,0),(5,2)),((6,0),(7,2))]
    
    assert set(exp_reg_moves) == set(reg_moves) 
    assert set(castle_moves) == set([])
    assert set(en_passant_moves) == set([])
    assert set(promotion_moves) == set([])
    
def legal_moves_test2():
    " test for any pins "
    # test White
    board =  Board_State()
    engine =  Chess_Engine()
    board.empty_board()
    board.put_piece((7,7),B_BISHOP)
    board.put_piece((0,0),W_KING)
    board.put_piece((1,1),W_ROOK)
    reg_moves,castle_moves,en_passant_moves,promotion_moves = engine.get_legal_moves(board)
    exp_reg_moves = [((0,0),(0,1)), ((0,0),(1,0))]
    
    assert set(exp_reg_moves) == set(reg_moves)
    assert set(castle_moves) == set([])
    assert set(en_passant_moves) == set([])
    assert set(promotion_moves) == set([])
    # test Black
    board =  Board_State()
    engine =  Chess_Engine()
    board.turn = BLACK
    board.empty_board()
    board.put_piece((7,7),W_BISHOP)
    board.put_piece((0,0),B_KING)
    board.put_piece((1,1),B_ROOK)
    reg_moves,castle_moves,en_passant_moves,promotion_moves = engine.get_legal_moves(board)
    exp_reg_moves = [((0,0),(0,1)), ((0,0),(1,0))]
    
    assert set(exp_reg_moves) == set(reg_moves)
    assert set(castle_moves) == set([])
    assert set(en_passant_moves) == set([])
    assert set(promotion_moves) == set([])
    
    
if __name__ == "__main__":
    legal_moves_test1()
    legal_moves_test2()
