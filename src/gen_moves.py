from Board import Board_State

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
    if colour == "W":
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
    else:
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
