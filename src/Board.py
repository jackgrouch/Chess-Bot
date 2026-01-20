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


class Board_State():
    """A class that holds the chess board state """
    def __init__(self):
        self.board = [['r','n','b','q','k','b','n','r'],
                    ['p','p','p','p','p','p','p','p'],
                    ['-','-','-','-','-','-','-','-'],
                    ['-','-','-','-','-','-','-','-'],
                    ['-','-','-','-','-','-','-','-'],
                    ['-','-','-','-','-','-','-','-'],
                    ['P','P','P','P','P','P','P','P'],
                    ['R','N','B','Q','K','B','N','R']]
        
        self.turn = WHITE
        self.last_kill = 0
        self.white_king_moved = False
        self.black_king_moved = False
        self.left_white_rook_moved = False
        self.right_white_rook_moved =  False
        self.left_black_rook_moved = False
        self.right_black_rook_moved =  False
        
        
        
        self.en_passant_white = None
        self.en_passant_black = None
        
        self.state_counter = {self.__hash__(): 1}
    
    def get_piece(self,pos:tuple):
        return self.board[pos[1]][pos[0]]
    def put_piece(self,pos:tuple,piece:str):
        """put a piece at position"""
        self.board[pos[1]][pos[0]] = piece
    def erase_position(self,pos: tuple):
        self.board[pos[1]][pos[0]] = '-'
    def load_board(self,board:list[list]):
        self.board =  board
    def get_all_flags(self):
        return (self.turn,self.last_kill,self.white_king_moved,
                self.left_white_rook_moved,self.right_white_rook_moved,
                self.en_passant_white,
                self.black_king_moved,self.left_black_rook_moved,
                self.right_black_rook_moved,self.en_passant_black)
        
    def empty_board(self):
        self.board = [['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-'],
                ['-','-','-','-','-','-','-','-']]
    def __hash__(self):
        # a zorbist hash function to get a unique id for the game state 
        Turn = 1 if self.turn == WHITE else 0
        W_Castle_Left =  not self.white_king_moved and not self.left_white_rook_moved
        W_Castle_Right =  not self.white_king_moved and not self.right_white_rook_moved
        B_Castle_Left =  not self.black_king_moved and not self.left_black_rook_moved
        B_Castle_Right =  not self.black_king_moved and not self.right_black_rook_moved
        En_Passant_Black = self.en_passant_black if self.en_passant_black is not None else 0
        En_Passant_White = self.en_passant_white if self.en_passant_white is not None else 0
        Board = ''.join(x for row in self.board for x in row)
        return hash((Turn,W_Castle_Left,W_Castle_Right,B_Castle_Left,B_Castle_Right,
                    En_Passant_Black,En_Passant_White,Board))
    def change_turn(self):
        """ change the turn make sure we remove en passant pawn exposure
        for the opposite player """
        if self.turn ==  WHITE:
            self.turn =  BLACK
            self.en_passant_black = None
        else:
            self.turn = WHITE
            self.en_passant_white = None
        
    def update_state_counter(self):
        """Update the repetition counter after a move"""
        key = hash(self)
        if key in self.state_counter:
            self.state_counter[key] += 1
        else:
            self.state_counter[key] = 1
        
    def apply_regular_move(self,move):
        
        move_from, move_to =  move
        flags = self.get_all_flags()
        put_at = ((move_from,self.get_piece(move_from)),(move_to,self.get_piece(move_to)))
        
        if self.turn == WHITE:
            piece = self.get_piece(move_from)
            # en passant exposed
            if piece == W_PAWN and move_to[1] == 4 and move_from[1] == 6:
                self.en_passant_white = move_to
            
            # moved a rook
            if piece == W_ROOK:
                # left rook has been moved now or in the past
                if move_from == (0,7):
                    self.left_white_rook_moved = True
                # right rook has been moved now or in the past
                elif move_from == (7,7):
                    self.right_white_rook_moved = True
            # moved the king
            if piece == W_KING:
                self.white_king_moved = True
            # did we move to an origin rook square
            if move_to == (0,0):
                self.left_black_rook_moved = True
            if move_to == (7,0):
                self.right_black_rook_moved = True
            # is any kill going to be made
            if is_black_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            self.erase_position(move_from)
            self.put_piece(move_to, piece)
            
        else:
            piece = self.get_piece(move_from)
            # en passant exposed
            if piece == B_PAWN and move_to[1] == 3 and move_from[1] == 1:
                self.en_passant_black = move_to
            else:
                self.en_passant_black = None
            # moved a rook
            if piece == B_ROOK:
                # left rook has been moved now or in the past
                if move_from == (0,0):
                    self.left_black_rook_moved = True
                # right rook has been moved now or in the past
                elif move_from == (7,0):
                    self.right_black_rook_moved = True
            # moved the king
            if piece == B_KING:
                self.black_king_moved = True
            # did we move to an origin rook square
            if move_to == (0,7):
                self.left_white_rook_moved = True
            if move_to == (7,7):
                self.right_white_rook_moved = True    
            # is a kill going to be made
            if is_white_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            # apply move
            self.erase_position(move_from)
            self.put_piece(move_to, piece)
        self.change_turn()
        self.update_state_counter()
        return flags,put_at
        
        
        
        
        
    def apply_promotion_move(self,move):
        
        move_from, move_to, new_piece =  move
        flags = self.get_all_flags()
        put_at = ((move_from,self.get_piece(move_from)),(move_to,self.get_piece(move_to)))
        if self.turn == WHITE:
            # did we move to an origin rook square
            if move_to == (0,0):
                self.left_black_rook_moved = True
            if move_to == (7,0):
                self.right_black_rook_moved = True
            # did we kill
            if is_black_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            
            # apply the move
            self.erase_position(move_from)
            self.put_piece(move_to, new_piece)
        else:
            # did we kill
            if is_white_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            # did we move to a rook origin square
            if move_to == (0,7):
                self.left_white_rook_moved = True
            if move_to == (7,7):
                self.right_white_rook_moved = True 
            #apply move
            self.erase_position(move_from)
            self.put_piece(move_to, new_piece)
        self.change_turn()
        self.update_state_counter()
        return flags,put_at
        
            
    def apply_enpassant_move(self,move):
        move_from,move_to = move
        flags = self.get_all_flags()
        put_at = ((move_from,self.get_piece(move_from)),
                (move_to,self.get_piece(move_to)),
                (self.en_passant_black,B_PAWN) 
                if self.turn == WHITE else (self.en_passant_white,W_PAWN))
        if self.turn == WHITE:
            
            # change kill status
            self.last_kill = 0
            # apply move
            self.erase_position(move_from)
            self.erase_position(self.en_passant_black)
            self.put_piece(move_to,W_PAWN)
        else: 
            # change kill status
            self.last_kill = 0
            # apply move 
            self.erase_position(move_from)
            self.erase_position(self.en_passant_white)
            self.put_piece(move_to, B_PAWN)
        self.change_turn()
        self.update_state_counter()
        return flags,put_at
        
    def apply_castle_move(self,move):
        # once we castle the king so all castling forbidden after that
        king_from,king_to,rook_from,rook_to = move
        flags = self.get_all_flags()
        put_at = ((king_from,self.get_piece(king_from)),
                (rook_from,self.get_piece(rook_from)),
                (king_to,self.get_piece(king_to)),
                (rook_to,self.get_piece(rook_to)))
        
        if self.turn == WHITE:
            self.white_king_moved = True
            
    
            # apply move
            self.put_piece(king_to,W_KING)
            self.put_piece(rook_to,W_ROOK)
            self.erase_position(king_from)
            self.erase_position(rook_from)
            
        else:
            self.black_king_moved = True
            king_from,king_to,rook_from,rook_to = move
            # apply move
            self.put_piece(king_to,B_KING)
            self.put_piece(rook_to,B_ROOK)
            self.erase_position(king_from)
            self.erase_position(rook_from)
    
        self.change_turn()
        self.update_state_counter()
        return flags,put_at
    
    def unmake_move(self,put_at: tuple,prev_flags:tuple):
        # remove current state from state counter
        key = self.__hash__()
        self.state_counter[key] -= 1
        # reset flags to whatever they where previously
        self.turn = prev_flags[0]
        self.last_kill = prev_flags[1]
        
        self.white_king_moved = prev_flags[2]
        self.left_white_rook_moved = prev_flags[3]
        self.right_white_rook_moved = prev_flags[4]
        self.en_passant_white = prev_flags[5]
        
        self.black_king_moved = prev_flags[6]
        self.left_black_rook_moved = prev_flags[7]
        self.right_black_rook_moved = prev_flags[8]
        self.en_passant_black = prev_flags[9]
        # unmake the move that was made
        for square,piece in put_at:
            self.put_piece(square,piece)
        
    