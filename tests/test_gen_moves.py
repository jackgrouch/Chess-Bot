

from src.Board import Board_State
from src.gen_moves import *
from src.Constants import *

WHITE = "W"
BLACK = "B"
def test_pawn_moves():
    # test white moves 
    # pawn can move two forward and does not kill own pieces
    
    board = Board_State()
    start = (4,6)
    one_forward = (4,5)
    two_forward = (4,4)
    diagonal_left = (3,5)
    diagonal_right = (5,5)
    board.put_piece(diagonal_left,"p")
    board.put_piece(diagonal_right,"p")
    moves = set(pawn_moves(start,WHITE,board))
    expected = set([(start,x) for x in [one_forward,two_forward,diagonal_left,diagonal_right]])
    assert moves == expected
    board = Board_State()
    # pawn does not kill its own pieces
    board = Board_State()
    start = (4,6)
    one_forward = (4,5)
    two_forward = (4,4)
    diagonal_left = (3,5)
    diagonal_right = (5,5)
    board.put_piece(diagonal_left,"P")
    board.put_piece(diagonal_right,"P")
    moves = set(pawn_moves(start,WHITE,board))
    expected = set([(start,x) for x in [one_forward,two_forward]])
    assert moves == expected
    #pawn does makes simple forward move 
    board = Board_State()
    start = (0,5)
    one_forward = (0,4)
    expected = set([(start,one_forward),])
    moves = set(pawn_moves(start,WHITE,board))
    assert moves == expected
    # pawn moves cant move forward if blocked
    board = Board_State()
    start = (0,5)
    one_forward = (0,4)
    board.put_piece(one_forward,"P")
    expected = []
    moves = pawn_moves(start,WHITE,board)
    assert moves == expected
    
    # test not promotion
    board = Board_State()
    board.empty_board()
    start = (0,1)
    board.put_piece(start,"P")
    assert pawn_moves(start,WHITE,board) == []
    
    
    # test black moves
    # can kill can move 1 and two forward
    board = Board_State()
    start = (4,1)
    diagonal_left = (3,2)
    diagonal_right = (5,2)
    one_forward = (4,2)
    two_forward = (4,3)
    board.put_piece(diagonal_left,"P")
    board.put_piece(diagonal_right,"P")
    moves = set(pawn_moves(start,BLACK,board))
    expected = set([(start,x) for x in [one_forward,two_forward,diagonal_left,diagonal_right]])
    
    assert moves == expected
    # if blocked can move 1 or two forward 
    board = Board_State()
    start = (4,1)
    diagonal_left = (3,2)
    diagonal_right = (5,2)
    one_forward = (4,2)
    two_forward = (4,3)
    board.put_piece(diagonal_left,"p")
    board.put_piece(diagonal_right,"p")
    moves = set(pawn_moves(start,BLACK,board))
    expected = set([(start,x) for x in [one_forward,two_forward]])
    assert moves == expected
    # move 1 forward
    board = Board_State()
    start = (0,2)
    one_forward = (0,3)
    moves = set(pawn_moves(start,BLACK,board))
    expected = set([(start,one_forward),])
    assert moves ==  expected
    # completely blocked
    board = Board_State()
    start = (0,2)
    one_forward = (0,3)
    board.put_piece(one_forward,"p")
    moves = pawn_moves(start,BLACK,board)
    expected = []
    assert moves ==  expected
    
    # test not promotion
    board = Board_State()
    board.empty_board()
    start = (0,6)
    board.put_piece(start,"p")
    assert pawn_moves(start,BLACK,board) == []
    
    
def test_knight_moves():
    "Only 1 test here it pretty much covers all the cases"
    # test white moves
    # test out of bound black taking 
    board = Board_State()
    board.put_piece((0,5),"p")
    board.put_piece((2,5),"P")
    start = (1,3)
    expected = [(0,5),(3,4),(3,2),(0,1),(2,1)]
    expected = set([(start,x) for x in expected])
    moves = set(Knight_moves(start,WHITE,board))
    assert moves == expected
    # test black moves
    board = Board_State()
    start  = (1,3)
    piece1 = (3,2)
    piece2 = (0,5)
    board.put_piece(piece1,"p")
    board.put_piece(piece2,"Q")
    
    expected = [(0,5),(2,5),(3,4)]
    expected = set([(start,x) for x in expected])
    moves = set(Knight_moves(start,BLACK,board))
    assert moves == expected
def test_rook_moves():
    # white rook
    board = Board_State()
    start = (4,4)
    expected = []
    for x in range(0,8):
        if x != 4:
            expected.append((start,(x,4)))
    for y in range(1,6):
        if y != 4:
            expected.append((start,(4,y)))
    expected = set(expected)
    moves = set(rook_moves(start,WHITE,board))
    assert moves == expected
    # black rook
    board = Board_State()
    start = (2,4)
    expected = []
    for x in range(0,8):
        if x != 2:
            expected.append((start,(x,4)))
    for y in range(2,7):
        if y != 4:
            expected.append((start,(2,y)))
    expected = set(expected)
    moves = set(rook_moves(start,BLACK,board))
    assert moves == expected
def test_bishop_moves():
    # white moves
    board = Board_State()
    start = (0,3)
    expected = [(1,2),(2,1),(1,4),(2,5)]
    expected = set([(start,x) for x in expected])
    actual = set(bishop_moves(start,WHITE,board))
    assert expected == actual
    # black moves 
    board = Board_State()
    start = (0,3)
    expected = [(1,2),(1,4),(2,5),(3,6)]
    expected = set([(start,x) for x in expected])
    actual = set(bishop_moves(start,BLACK,board))
    assert expected == actual
def test_king_moves(): 
    board = Board_State()
    directions = [(1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
    start = (4,4)
    white_piece = (3,4)
    expected = set([(start,(start[0]+dx,start[1]+dy)) for dx,dy in directions if (start[0]+dx,start[1]+dy) != white_piece])
    board.put_piece(white_piece,"P")
    actual = set(king_moves(start,WHITE,board))
    assert actual == expected
    
    board = Board_State()
    directions = [(1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
    start = (4,4)
    black_piece = (3,4)
    expected = set([(start,(start[0]+dx,start[1]+dy)) for dx,dy in directions if (start[0]+dx,start[1]+dy) != black_piece])
    board.put_piece(black_piece,"p")
    actual = set(king_moves(start,BLACK,board))
    assert actual == expected
def test_square_attacked():
    # white square 
    board = Board_State()
    # empty the board
    board.empty_board()
    start = (3,3)
    pawn_attacker = (2,2)
    board.put_piece(pawn_attacker,"p")
    assert square_attacked(start,WHITE,board) == True
    board.erase_position(pawn_attacker)
    
    bishop_attacker = (7,7)
    board.put_piece(bishop_attacker,"b")
    assert square_attacked(start,WHITE,board) ==  True
    board.erase_position(bishop_attacker)
    
    queen_attacker = (6,0)
    board.put_piece(queen_attacker,"q")
    assert square_attacked(start,WHITE,board) == True
    board.erase_position(queen_attacker)
    
    queen_attacker = (3,7)
    board.put_piece(queen_attacker,"q")
    assert square_attacked(start,WHITE,board) == True
    board.erase_position(queen_attacker)
    
    rook_attacker = (7,3)
    board.put_piece(rook_attacker,"r")
    assert square_attacked(start,WHITE,board) == True
    board.erase_position(rook_attacker)
    
    king_attacker = (4,4)
    board.put_piece(king_attacker,"k")
    assert square_attacked(start,WHITE,board) == True
    board.erase_position(king_attacker)
    
    knight_attacker = (2,1)
    board.put_piece(knight_attacker,"n")
    assert square_attacked(start,WHITE,board) == True
    board.erase_position(king_attacker)
    
    
    
    
    
    board = Board_State()
    # empty the board
    board.empty_board()
    start = (3,3)
    pawn_attacker = (4,4)
    board.put_piece(pawn_attacker,"P")
    assert square_attacked(start,BLACK,board) == True
    board.erase_position(pawn_attacker)
    
    bishop_attacker = (7,7)
    board.put_piece(bishop_attacker,"B")
    assert square_attacked(start,BLACK,board) ==  True
    board.erase_position(bishop_attacker)
    
    queen_attacker = (6,0)
    board.put_piece(queen_attacker,"Q")
    assert square_attacked(start,BLACK,board) == True
    board.erase_position(queen_attacker)
    
    queen_attacker = (3,7)
    board.put_piece(queen_attacker,"Q")
    assert square_attacked(start,BLACK,board) == True
    board.erase_position(queen_attacker)
    
    rook_attacker = (7,3)
    board.put_piece(rook_attacker,"R")
    assert square_attacked(start,BLACK,board) == True
    board.erase_position(rook_attacker)
    
    king_attacker = (4,4)
    board.put_piece(king_attacker,"K")
    assert square_attacked(start,BLACK,board) == True
    board.erase_position(king_attacker)
    
    knight_attacker = (2,1)
    board.put_piece(knight_attacker,"N")
    assert square_attacked(start,BLACK,board) == True
    board.erase_position(king_attacker)
def test_castle_queen_side():
    # white checks 
    board = Board_State()
    board.empty_board()
    # in check
    board.white_checked = True
    assert castle_queen_side(WHITE,board) == False
    board.white_checked = False
    # moved king 
    board.white_king_moved = True
    assert castle_queen_side(WHITE,board) == False
    board.white_king_moved = False
    # moved rook
    board.left_white_rook_moved = True
    assert castle_queen_side(WHITE,board) == False
    board.left_white_rook_moved = False
    
    squares = [("Q",(1,7)),['b',(2,7)],('N',(3,7))]
    # piece blocking square 
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_queen_side(WHITE,board) == False
        board.erase_position(square)
    squares = [("h",(0,6)),("r",(3,1))] 
    # piece attacking square 
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_queen_side(WHITE,board) == False
        board.erase_position(square)
        
        
    # black checks 
    board = Board_State()
    board.empty_board()
    # in check
    board.black_checked = True
    assert castle_queen_side(BLACK,board) == False
    board.black_checked = False
    # moved king 
    board.black_king_moved = True
    assert castle_queen_side(BLACK,board) == False
    board.black_king_moved = False
    # moved rook
    board.left_black_rook_moved = True
    assert castle_queen_side(BLACK,board) == False
    board.left_black_rook_moved = False
    
    squares = [("q",(1,0)),['B',(2,0)],('n',(3,0))]
    # piece blocking square 
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_queen_side(BLACK,board) == False
        board.erase_position(square)
        
    squares = [("H",(0,2)),("R",(3,6))] 
    # piece attacking square 
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_queen_side(BLACK,board) == False
        board.erase_position(square)
        
def test_castle_king_side():
    # white checks 
    board = Board_State()
    board.empty_board()
    # in check
    board.white_checked = True
    assert castle_king_side(WHITE,board) == False
    board.white_checked = False
    # moved king 
    board.white_king_moved = True
    assert castle_king_side(WHITE,board) == False
    board.white_king_moved = False
    # moved rook
    board.right_white_rook_moved = True
    assert castle_king_side(WHITE,board) == False
    board.right_white_rook_moved = False
    
    squares = [("Q",(5,7)),['b',(6,7)]]
    # piece blocking square 
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_king_side(WHITE,board) == False
        board.erase_position(square)
    squares = [("q",(2,4)),("r",(6,1))]
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_king_side(WHITE,board) == False
        board.erase_position(square)
        
    # black checks 
    board = Board_State()
    board.empty_board()
    # in check
    board.black_checked = True
    assert castle_king_side(BLACK,board) == False
    board.black_checked = False
    # moved king 
    board.black_king_moved = True
    assert castle_king_side(BLACK,board) == False
    board.black_king_moved = False
    # moved rook
    board.right_black_rook_moved = True
    assert castle_king_side(BLACK,board) == False
    board.right_black_rook_moved = False
    
    squares = [("q",(5,0)),['B',(6,0)]]
    # piece blocking square 
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_king_side(BLACK,board) == False
        board.erase_position(square)
    squares = [("R",(5,6)),("B",(0,6))]
    # square attacked
    for piece, square in squares:
        board.put_piece(square,piece)
        assert castle_king_side(BLACK,board) == False
        board.erase_position(square)
def test_en_passant():
    """ tests wether en_passant functionality behaves correctly"""
    board =  Board_State()
    # white tests
    exposed = (1,3)
    board.put_piece(exposed,"p")
    board.erase_position((1,1))
    board.put_piece((0,3),"P")
    board.put_piece((2,3),"P")
    assert en_passant(WHITE,board) == []
    board.en_passant_black = exposed
    assert set(en_passant(WHITE,board)) == set([((0,3),(1,2)),((2,3),(1,2))])
    board.en_passant_black = None
    
    board =  Board_State()
    # black tests
    exposed = (1,4)
    board.put_piece(exposed,"P")
    board.erase_position((1,6))
    board.put_piece((0,4),"p")
    board.put_piece((2,4),"p")
    assert en_passant(BLACK,board) == []
    board.en_passant_white = exposed
    assert set(en_passant(BLACK,board)) == set([((0,4),(1,5)),((2,4),(1,5))])
    board.en_passant_white = None
def test_promotion():
    # white tests
    board = Board_State()
    board.empty_board()
    board.put_piece((1,1),"P")
    board.put_piece((0,0),"r")
    
    board.put_piece((6,1),"P")
    board.put_piece((6,0),"Q")
    board.put_piece((5,0),"n")
    actual = promotion(WHITE,board)
    expected = [((1,1),(1,0),x) for x in ['R','N','B','Q']] + [((6,1),(5,0),x) for x in ['R','N','B','Q']] \
        + [((1,1),(0,0),x) for x in ['R','N','B','Q']]
    assert set(actual) == set(expected)
    
    # black tests
    board = Board_State()
    board.empty_board()
    board.put_piece((1,6),"p")
    board.put_piece((0,7),"K")
    board.put_piece((2,7),"Q")
    
    
    board.put_piece((6,6),"p")
    board.put_piece((6,7),"r")
    board.put_piece((7,7),"R")

    actual = promotion(BLACK,board)
    expected = [((1,6),(1,7),x) for x in ['r','n','b','q']] + [((6,6),(7,7),x) for x in ['r','n','b','q']] \
            + [((1,6),(0,7),x) for x in ['r','n','b','q']] + [((1,6),(2,7),x) for x in ['r','n','b','q']]
    assert set(actual) == set(expected)
    
    
    

if __name__ == "__main__":
    # run all tests 
    test_pawn_moves()
    test_knight_moves()
    test_rook_moves()
    test_bishop_moves()
    test_king_moves()
    test_square_attacked()
    test_castle_king_side()
    test_castle_queen_side()
    test_en_passant()
    test_promotion()