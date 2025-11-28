

from src.Board import Board_State
from src.gen_moves import pawn_moves,Knight_moves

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
    
    
    
    

    
    
    
    
    

    
    
    
    
    
    
    
    
if __name__ == "__main__":
    test_pawn_moves()
    test_knight_moves()