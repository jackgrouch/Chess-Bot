from .Board import Board_State
from .Constants import *
# helper functions
def is_white_piece(piece):
    if piece.isupper():
        return True
    else:
        return False
def is_black_piece(piece):
    if piece.islower():
        return True
    else:
        return False

def in_bounds(pos):
    x,y = pos
    if ((0 <= x and x <= 7) and (0 <= y and y <= 7)):
        return True
    else:
        return False


def pawn_moves(pos:tuple,colour:str,board:Board_State):
    """ get all the ways a pawn can move given board state"""
    moves = []
    x_pos,y_pos = pos
    # white pawn
    
    if colour == WHITE and y_pos != 1:
        # the 2 move up rule 
        if (y_pos == 6 and board.get_piece((x_pos,y_pos-2)) == "-" \
            and board.get_piece((x_pos,y_pos-1)) == "-"):
            moves.append((pos,(x_pos,y_pos-2)))
        # the standard 1 move up rule
        if board.get_piece((x_pos,y_pos-1)) == "-":
            moves.append((pos,(x_pos,y_pos-1)))
        # the diagonal take to the left
        if in_bounds((x_pos-1,y_pos-1)) and is_black_piece(board.get_piece((x_pos-1,y_pos-1))):
            
            moves.append((pos,(x_pos-1,y_pos-1)))
        # the diagonal take to the right 
        if in_bounds((x_pos+1,y_pos-1)) and is_black_piece(board.get_piece((x_pos+1,y_pos-1))):
            moves.append((pos,(x_pos+1,y_pos-1)))
        
    elif colour == BLACK and y_pos != 6:
        # the 2 move up rule
        if (y_pos == 1 and board.get_piece((x_pos,y_pos+2)) == "-" \
            and board.get_piece((x_pos,y_pos+1))) == "-":
            moves.append((pos,(x_pos,y_pos+2)))
        # the 1 move up rule
        if board.get_piece((x_pos,y_pos+1)) == "-":
            moves.append((pos,(x_pos,y_pos+1)))
        # the diagonal take left rule
        if in_bounds((x_pos-1,y_pos+1)) and is_white_piece(board.get_piece((x_pos-1,y_pos+1))):
            moves.append((pos,(x_pos-1,y_pos+1)))
        # the diagonal take right rule
        if in_bounds((x_pos+1,y_pos+1)) and is_white_piece(board.get_piece((x_pos+1,y_pos+1))):
            moves.append((pos,(x_pos+1,y_pos+1)))
    return moves

def Knight_moves(pos:tuple,colour:str,board: Board_State):
    " get all the knight moves that can be made"
    moves = []
    # if white knight
    if colour == WHITE:
        pos_x,pos_y = pos
        # iterate through all the L shapes a knight can make
        for delta_x,delta_y in [(1,2),(1,-2),(2,1),(2,-1),(-1,2),(-1,-2),(-2,1),(-2,-1)]:
            # get move to position and square and check if move_to is inbounds
            move_to = (pos_x+delta_x,pos_y+delta_y)
            if in_bounds(move_to):
                square = board.get_piece(move_to) 
                # check if square is empty or has an enemy at that position
                if (square == "-" or is_black_piece(square)):
                    moves.append((pos,move_to))
        return moves
    # if black knight
    else:
        pos_x,pos_y = pos
        # iterate through all the L shapes a knight can make
        for delta_x,delta_y in [(1,2),(1,-2),(2,1),(2,-1),(-1,2),(-1,-2),(-2,1),(-2,-1)]:
            # get move to position and square check inbounds
            move_to = (pos_x+delta_x,pos_y+delta_y)
            if in_bounds(move_to):
                square = board.get_piece(move_to) 
                # empty or has an enemy at that position
                if (square == "-" or is_white_piece(square)):
                    moves.append((pos,move_to))
        return moves
        
def bishop_moves(pos:tuple,colour:str,board: Board_State):
    x_pos,y_pos = pos
    directions = [(1,1),(1,-1),(-1,1),(-1,-1)]
    moves = []
    if colour == WHITE:
        # iterate through the magnitude and direction
        for alpha in range(1,8):
            # check if all directions are exhausted
            if len(directions) == 0:
                break
            next_directions = []
            for x_delta,y_delta in directions:
                # compute next position
                move_to = (x_pos + alpha*x_delta,y_pos + alpha*y_delta)
                if in_bounds(move_to):
                    square = board.get_piece(move_to)
                    # if empty square then you can move to it
                    if square == "-":
                        moves.append((pos,move_to))
                        next_directions.append((x_delta,y_delta))
                    # if black piece you can move to it but cant move beyond that
                    # piece
                    elif is_black_piece(square):
                        moves.append((pos,move_to))
                    # otherwise its a white piece which means you cant move to
                    # that square
                    else:
                        pass
            directions = next_directions
    else: 
        # iterate through the magnitude and direction
        for alpha in range(1,8):
            # check if all directions are exhausted
            if len(directions) == 0:
                break
            next_directions = []
            for x_delta,y_delta in directions:
                # compute next position
                move_to = (x_pos + alpha*x_delta,y_pos + alpha*y_delta)
                if in_bounds(move_to):
                    square = board.get_piece(move_to)
                    # if empty square then you can move to it
                    if square == "-":
                        moves.append((pos,move_to))
                        next_directions.append((x_delta,y_delta))
                    # if its a white piece you can move to it but cant move beyond that
                    # piece
                    elif is_white_piece(square):
                        moves.append((pos,move_to))
                    # otherwise its a black piece which means you cant move to
                    # that square
                    else:
                        pass
            directions = next_directions
    return moves
            
def rook_moves(pos:tuple,colour:str,board: Board_State):
    x_pos,y_pos = pos
    directions = [(1,0),(0,1),(-1,0),(0,-1)]
    moves = []
    if colour == WHITE:
        # iterate through the magnitude and direction
        for alpha in range(1,8):
            # check if all directions are exhausted
            if len(directions) == 0:
                break
            next_directions = []
            for x_delta,y_delta in directions:
                # compute next position
                move_to = (x_pos + alpha*x_delta,y_pos + alpha*y_delta)
                if in_bounds(move_to):
                    square = board.get_piece(move_to)
                    # if empty square then you can move to it
                    if square == "-":
                        moves.append((pos,move_to))
                        next_directions.append((x_delta,y_delta))
                    # if black piece you can move to it but cant move beyond that
                    # piece
                    elif is_black_piece(square):
                        moves.append((pos,move_to))
                    # otherwise its a white piece which means you cant move to
                    # that square
                    else:
                        pass
            directions = next_directions
    else: 
        # iterate through the magnitude and direction
        for alpha in range(1,8):
            # check if all directions are exhausted
            if len(directions) == 0:
                break
            next_directions = []
            for x_delta,y_delta in directions:
                # compute next position
                move_to = (x_pos + alpha*x_delta,y_pos + alpha*y_delta)
                if in_bounds(move_to):
                    square = board.get_piece(move_to)
                    # if empty square then you can move to it
                    if square == "-":
                        moves.append((pos,move_to))
                        next_directions.append((x_delta,y_delta))
                    # if its a white piece you can move to it but cant move beyond that
                    # piece
                    elif is_white_piece(square):
                        moves.append((pos,move_to))
                    # otherwise its a black piece which means you cant move to
                    # that square
                    else:
                        pass
            directions = next_directions
    return moves

def queen_moves(pos: tuple,colour:str,board: Board_State):
    """ generate all the moves a queen can make which is actually
    just the same moves rook + bishop can make"""
    return rook_moves(pos,colour,board)+bishop_moves(pos,colour,board)

def king_moves(pos:tuple,colour:str,board: Board_State):
    """ all the positions a king can move to"""
    x_pos,y_pos = pos
    directions = [(1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
    moves = []
    if colour == WHITE:
        # iterate through all directions if empty square or square contains enemy you can move
        for x_delta,y_delta in directions:
            move_to = (x_pos+x_delta,y_pos+y_delta)
            if in_bounds(move_to):
                square = board.get_piece(move_to)
                if (square == "-" or is_black_piece(square)):
                    moves.append((pos,move_to))
    else:
        # iterate through all directions if empty square or square contains enemy you can move
        for x_delta,y_delta in directions:
            move_to = (x_pos+x_delta,y_pos+y_delta)
            if in_bounds(move_to):
                square = board.get_piece(move_to)
                if (square == "-" or is_white_piece(square)):
                    moves.append((pos,move_to))
    return moves

def square_attacked(pos:tuple,colour:str,board: Board_State):
    if colour == WHITE:
        x_pos,y_pos = pos
        # check if pawn is attacking square 
        if in_bounds((x_pos-1,y_pos-1)) and board.get_piece((x_pos-1,y_pos-1)) == 'p':
            return True
        elif in_bounds((x_pos+1,y_pos-1)) and board.get_piece((x_pos+1,y_pos-1)) == 'p':
            return True
        squares = bishop_moves(pos,colour,board)
        # check if getting attacked from the diagonal
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "q" or attacker == "b":
                return True
        # check if getting attacked from the adjacent square
        squares = rook_moves(pos,colour,board)
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "q" or attacker == "r":
                return True
        squares = Knight_moves(pos,colour,board)
        # check if your getting attacked by a Knight
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "n":
                return True
        squares = king_moves(pos,colour,board)
        # check if the king is attacking the square
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "k":
                return True
    else:
        x_pos,y_pos = pos
        # check if pawn is attacking square 
        if in_bounds((x_pos-1,y_pos+1)) and board.get_piece((x_pos-1,y_pos+1)) == 'P':
            return True
        elif in_bounds((x_pos+1,y_pos+1)) and board.get_piece((x_pos+1,y_pos+1)) == 'P':
            return True
        # check if getting attacked from the diagonal
        squares = bishop_moves(pos,colour,board)
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "Q" or attacker == "B":
                return True
        squares = rook_moves(pos,colour,board)
        # check if getting attacked from the adjacent squares
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "Q" or attacker == "R":
                return True
        # check if your getting attacked by a Knight
        squares = Knight_moves(pos,colour,board)
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "N":
                return True
        # check if the king is attacking the square
        squares = king_moves(pos,colour,board)
        for _,square in squares:
            attacker = board.get_piece(square)
            if attacker == "K":
                return True
    return False
def castle_queen_side(colour:str,board: Board_State):
    """return True if we can castle queen side """
    if colour == WHITE:
        # you cant be in check you can not have moved your king you can not have moved your left rook
        if board.white_king_moved or board.left_white_rook_moved or king_attacked(WHITE,board):
            return False
        
        squares = [(2,7),(3,7)]
        for square in squares:
            # the squares that the king moves through can not be under attack
            if square_attacked(square,WHITE,board):
                return False
        squares = [(1,7),(2,7),(3,7)]
        for square in squares:
            # there must be only empty squares between king and rook
            if square != "-":
                return False
        return True
    else:
        # you cant be in check you can not have moved your king you can not have moved your left rook
        if board.black_king_moved or board.left_black_rook_moved or king_attacked(BLACK,board):
            return False
        squares = squares = [(2,0),(3,0)]
        for square in squares:
            # the squares that the king moves through can not be under attack
            if square_attacked(square,BLACK,board):
                return False
        squares = [(1,0),(2,0),(3,0)]
        for square in squares:
            # there must be only empty squares between king and rook
            if square != "-":
                return False
        return True
    
def castle_king_side(colour:str,board: Board_State):
    """return True if we can castle queen side """
    if colour == WHITE:
        # you cant be in check you can not have moved your king you can not have moved your left rook
        if board.white_king_moved or board.right_white_rook_moved or king_attacked(WHITE,board):
            return False
        squares = [(5,7),(6,7)]
        for square in squares:
            # the squares that the king moves through can not be under attack
            if square_attacked(square,WHITE,board) or square != "-":
                return False
        return True
    else:
        # you cant be in check you can not have moved your king you can not have moved your left rook
        if board.black_king_moved or board.right_black_rook_moved or king_attacked(BLACK,board):
            return False
        squares = [(5,0),(6,0)]
        for square in squares:
            # the squares that the king moves through can not be under attack
            if square_attacked(square,BLACK,board) or square != "-":
                return False
        return True

def en_passant(colour:str,Board:Board_State):
    """ check if you can make an en_passant move on an
    en_passant exposed piece
    """
    moves = []
    if colour == WHITE:
        if Board.en_passant_black is None:
            return moves
        else:
            pos_x,pos_y = Board.en_passant_black
            # check the left side of the en_passant exposed black pawn 
            # if it has a white pawn then that white pawn can go make the kill.
            if in_bounds((pos_x-1,pos_y)) and Board.get_piece((pos_x-1,pos_y)) == "P":
                moves.append(((pos_x-1,pos_y),(pos_x,pos_y-1)))
            # same logic here but for right side
            if in_bounds((pos_x+1,pos_y)) and Board.get_piece((pos_x+1,pos_y)) == "P":
                moves.append(((pos_x+1,pos_y),(pos_x,pos_y-1)))
    else:
        if Board.en_passant_white is None:
            return moves
        else:
            pos_x,pos_y = Board.en_passant_white
            
            # check the left side of the en_passant exposed white pawn 
            # if it has a black pawn then that black pawn can go make the kill.
            if in_bounds((pos_x-1,pos_y)) and Board.get_piece((pos_x-1,pos_y)) == "p":
                moves.append(((pos_x-1,pos_y),(pos_x,pos_y+1)))
            # same logic here but for right side
            if in_bounds((pos_x+1,pos_y)) and Board.get_piece((pos_x+1,pos_y)) == "p":
                moves.append(((pos_x+1,pos_y),(pos_x,pos_y+1)))
    return moves

def promotion(colour:str,Board: Board_State):
    """generate all the promotion moves that can be made"""
    moves = []
    if colour == WHITE:
        y_pos = 1
        for x_pos in range(0,8):
            if Board.get_piece((x_pos,y_pos)) == "P":
                if Board.get_piece((x_pos,y_pos-1)) == "-": 
                    moves.append(((x_pos,y_pos),(x_pos,y_pos-1),"R"))
                    moves.append(((x_pos,y_pos),(x_pos,y_pos-1),"N"))
                    moves.append(((x_pos,y_pos),(x_pos,y_pos-1),"B"))
                    moves.append(((x_pos,y_pos),(x_pos,y_pos-1),"Q"))
                if in_bounds((x_pos-1,y_pos-1)) and is_black_piece(Board.get_piece((x_pos-1,y_pos-1))):
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos-1),"R"))
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos-1),"N"))
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos-1),"B"))
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos-1),"Q"))
                if in_bounds((x_pos+1,y_pos-1)) and is_black_piece(Board.get_piece((x_pos+1,y_pos-1))):
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos-1),"R"))
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos-1),"N"))
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos-1),"B"))
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos-1),"Q"))
    else:
        y_pos = 6
        for x_pos in range(0,8):
            if Board.get_piece((x_pos,y_pos)) == "p":
                if Board.get_piece((x_pos,y_pos+1)) == "-":
                    moves.append(((x_pos,y_pos),(x_pos,y_pos+1),"r"))
                    moves.append(((x_pos,y_pos),(x_pos,y_pos+1),"n"))
                    moves.append(((x_pos,y_pos),(x_pos,y_pos+1),"b"))
                    moves.append(((x_pos,y_pos),(x_pos,y_pos+1),"q"))
                if in_bounds((x_pos-1,y_pos+1)) and is_white_piece(Board.get_piece((x_pos-1,y_pos+1))):
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos+1),"r"))
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos+1),"n"))
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos+1),"b"))
                    moves.append(((x_pos,y_pos),(x_pos-1,y_pos+1),"q"))
                if in_bounds((x_pos+1,y_pos+1)) and is_white_piece(Board.get_piece((x_pos+1,y_pos+1))):
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos+1),"r"))
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos+1),"n"))
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos+1),"b"))
                    moves.append(((x_pos,y_pos),(x_pos+1,y_pos+1),"q"))
    return moves 


def king_attacked(colour,Board: Board_State):
    if colour == WHITE:
        for x_pos in range(0,8):
            for y_pos in range(0,8):
                if Board.get_piece((x_pos,y_pos)) == W_KING:
                    return square_attacked((x_pos,y_pos),WHITE,Board)
    elif colour == BLACK:
        for x_pos in range(0,8):
            for y_pos in range(0,8):
                if Board.get_piece((x_pos,y_pos)) == B_KING:
                    return square_attacked((x_pos,y_pos),BLACK,Board)