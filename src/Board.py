from .Constants import *
from gen_moves import is_white_piece, is_black_piece, king_attacked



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
        self.draw = False
        
        
        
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
        
    def update_state_counter(self):
        """Update the repetition counter after a move"""
        key = hash(self)
        if key in self.state_counter:
            self.state_counter[key] += 1
            if self.state_counter[key] >= 3:
                self.draw = True  # threefold repetition
        else:
            self.state_counter[key] = 1
        
    def apply_regular_move(self,move):
        if self.turn == WHITE:
            move_from, move_to =  move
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
            # is a kill going to be made
            if is_black_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            self.erase_position(move_from)
            self.put_piece(move_to, piece)
            self.turn = BLACK
            self.en_passant_black = None
        else:
            move_from, move_to =  move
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
            # is a kill going to be made
            if is_white_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            # apply move
            self.erase_position(move_from)
            self.put_piece(move_to, piece)
            # change turn
            self.turn = WHITE
            self.en_passant_white =  None
        self.update_state_counter()
        
        
        
        
    def apply_promotion_move(self,move):
        move_from,move_to,new_piece = move
        if self.turn == WHITE:
            # did we kill
            if is_black_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            # apply the move
            self.erase_position(move_from)
            self.put_piece(move_to, new_piece)
            # change the turn and make them unexposed
            self.turn = BLACK
            self.en_passant_black = None
        else:
            # did we kill
            if is_white_piece(self.get_piece(move_to)):
                self.last_kill = 0
            else:
                self.last_kill += 1
            #apply move
            self.erase_position(move_from)
            self.put_piece(move_to, new_piece)
            # change turn and make them unexposed
            self.turn = WHITE
            self.en_passant_white = None
        self.update_state_counter()
            
    def apply_enpassant_move(self,move):
        if self.turn == WHITE:
            move_from,move_to = move
            self.last_kill = 0
            self.erase_position(move_from)
            self.erase_position(self.en_passant_black)
            self.put_piece(move_to,W_PAWN)
            self.en_passant_black = None
            self.turn = BLACK
        else: 
            move_from,move_to = move
            self.last_kill = 0
            self.erase_position(move_from)
            self.erase_position(self.en_passant_white)
            self.put_piece(move_to, B_PAWN)
            self.en_passant_white = None
            self.turn = WHITE
        self.update_state_counter()
        
    def apply_castle_move(self,move):
        # once we castle the king so all castling forbidden after that
        if self.turn == WHITE:
            self.white_king_moved = True
            king_from,king_to,rook_from,rook_to = move
            self.put_piece(king_to,W_KING)
            self.put_piece(rook_to,W_ROOK)
            self.erase_position(king_from)
            self.erase_position(rook_from)
            self.en_passant_black = None
            self.turn = BLACK
        else:
            self.black_king_moved = True
            king_from,king_to,rook_from,rook_to = move
            self.put_piece(king_to,B_KING)
            self.put_piece(rook_to,B_ROOK)
            self.erase_position(king_from)
            self.erase_position(rook_from)
            self.en_passant_white = None
            self.turn = WHITE
        self.update_state_counter()
            
        
    