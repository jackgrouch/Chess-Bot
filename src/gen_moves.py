from src.Board import Board_State
WHITE = "W"
BLACK = "B"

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
    if colour == WHITE:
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

def Knight_moves(pos:tuple,colour:str,board: Board_State):
    " get all the knight moves that can be made"
    moves = []
    # if white knight
    if colour == WHITE:
        pos_x,pos_y = pos
        # iterate through all the L shapes a knight can make
        for delta_x,delta_y in [(1,2),(1,-2),(2,1),(2,-1),(-1,2),(-1,-2),(-2,1),(-2,-1)]:
            # get move to position and square
            move_to = (pos_x+delta_x,pos_y+delta_y)
            square = board.get_piece(move_to) 
            # check if square is inbounds and empty or has an enemy at that position
            if in_bounds(move_to) and (square == "-" or is_black_piece(square)):
                moves.append((pos,move_to))
        return moves
    # if black knight
    else:
        pos_x,pos_y = pos
        # iterate through all the L shapes a knight can make
        for delta_x,delta_y in [(1,2),(1,-2),(2,1),(2,-1),(-1,2),(-1,-2),(-2,1),(-2,-1)]:
            # get move to position and square
            move_to = (pos_x+delta_x,pos_y+delta_y)
            square = board.get_piece(move_to) 
            # check if square is inbounds and empty or has an enemy at that position
            if in_bounds(move_to) and (square == "-" or is_white_piece(square)):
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
            square = board.get_piece(move_to)
            if in_bounds(move_to) and (square == "-" or is_black_piece(square)):
                moves.append((pos,move_to))
    else:
        # iterate through all directions if empty square or square contains enemy you can move
        for x_delta,y_delta in directions:
            move_to = (x_pos+x_delta,y_pos+y_delta)
            square = board.get_piece(move_to)
            if in_bounds(move_to) and (square == "-" or is_white_piece(square)):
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