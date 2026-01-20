from src.Board import Board_State
from src.Constants import *
def test1():
    board1 = Board_State()
    board1.erase_position((0,6))
    board1.erase_position((0,1))
    board1.apply_regular_move(((0,7),(0,0)))
    
    board2 = Board_State()
    board2.erase_position((0,6))
    board2.erase_position((0,1))
    board2.erase_position((0,7))
    board2.put_piece((0,0), W_ROOK)
    board2.left_black_rook_moved = True
    board2.left_white_rook_moved = True
    board2.turn = BLACK
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved 
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    
    board1.apply_regular_move(((3,1),(3,3)))
    board2.erase_position((3,1))
    board2.put_piece((3,3),B_PAWN)
    board2.en_passant_black = (3,3)
    board2.turn = WHITE
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    
    board2.en_passant_black = None
    board1.apply_regular_move(((6,7),(5,5)))
    board2.erase_position((6,7))
    board2.put_piece((5,5), W_KNIGHT)
    board2.turn = BLACK
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    
    
    board1.apply_regular_move(((4,0),(3,1)))
    board2.erase_position((4,0))
    board2.put_piece((3,1),B_KING)
    board2.black_king_moved = True
    board2.turn = WHITE
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    
    board1.apply_regular_move(((6,6),(6,4)))
    board2.en_passant_white = (6,4)
    board2.erase_position((6,6))
    board2.put_piece((6,4),W_PAWN)
    board2.turn = BLACK
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    board2.en_passant_white = None
    
    board1.put_piece((0,6),B_PAWN)
    board2.put_piece((0,6),B_PAWN)
    board1.apply_promotion_move(((0,6),(0,7),W_QUEEN))
    board2.erase_position((0,6))
    board2.put_piece((0,7),W_QUEEN)
    board2.turn = WHITE
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    
    board1.erase_position((5,7))
    board2.erase_position((5,7))
    board1.apply_castle_move(W_KINGSIDE_CASTLE)
    board2.white_king_moved = True
    board2.erase_position((4,7))
    board2.erase_position((7,7))
    board2.put_piece((6,7),W_KING)
    board2.put_piece((5,7),W_ROOK)
    board2.turn = BLACK
    
    assert board1.left_black_rook_moved == board2.left_black_rook_moved
    assert board1.left_white_rook_moved == board2.left_white_rook_moved
    assert board1.right_black_rook_moved == board2.right_black_rook_moved
    assert board1.right_white_rook_moved == board2.right_white_rook_moved
    assert board1.white_king_moved == board2.white_king_moved
    assert board1.black_king_moved == board2.black_king_moved
    assert board1.board == board2.board
    assert board1.turn == board2.turn
    assert board1.en_passant_black == board2.en_passant_black
    assert board1.en_passant_white == board2.en_passant_white
    assert board1.__hash__() == board2.__hash__()
    
def test2():
    board = [['-','-','-','-','k','-','-','b'],
                ['-','-','P','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','P','p','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','-']]
    board1 = Board_State()
    board1.turn = BLACK
    board1.left_black_rook_moved = True
    board1.right_black_rook_moved = True
    board1.right_white_rook_moved = True
    
    
    board1.load_board(board)
    board1.en_passant_white = (4,4)
    board1.apply_enpassant_move(((5,4),(4,5)))
    assert board1.board == [['-','-','-','-','k','-','-','b'],
                ['-','-','P','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','p','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','-']]
    assert board1.en_passant_white ==  None
    assert board1.turn == WHITE
    
    
    
    
    board = [['-','-','-','-','k','-','-','b'],
                ['-','-','P','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','P','p','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','-']]
    board1 = Board_State()
    board1.left_black_rook_moved = True
    board1.right_black_rook_moved = True
    board1.right_white_rook_moved = True
    board1.en_passant_black = (4,3)
    
    
    board1.load_board(board)
    board1.apply_enpassant_move(((3,3),(4,2)))
    assert board1.board == [['-','-','-','-','k','-','-','b'],
                ['-','-','P','-','-','-','-','-'],
                ['-','-','-','-','P','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','-']]
    assert board1.en_passant_black ==  None
    assert board1.turn == BLACK
    
def test3():
    board = [['r','-','-','-','k','-','-','r'],
                ['-','P','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','p','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','R']]
    board1 = Board_State()
    board1.load_board(board)
    board1.apply_promotion_move(((1,1),(0,0),W_KNIGHT))
    assert board1.board == [['N','-','-','-','k','-','-','r'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','p','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','R']]
    assert board1.left_black_rook_moved == True
    assert board1.turn == BLACK
    
    board = [['r','-','-','-','k','-','-','r'],
                ['-','P','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','p','-','-','-','-','-','-'],
                ['R','-','-','-','K','-','-','R']]
    board2 = Board_State()
    board2.turn = BLACK
    board2.load_board(board)
    board2.apply_promotion_move(((1,6),(0,7),B_KNIGHT))
    
    assert board2.board == [['r','-','-','-','k','-','-','r'],
                ['-','-','-','-','P','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['n','-','-','-','K','-','-','R']]
    
    assert board2.left_black_rook_moved == True
    assert board2.turn == WHITE
    
    
    
    
    
    
if __name__ == "__main__":
    test1()
    test2()
    test3()
    