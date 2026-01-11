from Constants import *
from gen_moves import *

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
        
        
        self.seen_states = {self.__hash__(),}
        self.last_kill = 0
        
        
        self.turn = WHITE
        self.white_king_moved = False
        self.black_king_moved = False
        self.left_white_rook_moved = False
        self.right_white_rook_moved =  False
        self.left_black_rook_moved = False
        self.right_black_rook_moved =  False
        
        self.white_checked = False
        self.black_checked = False
        
        self.en_passant_white = None
        self.en_passant_black = None
        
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
        return hash(Turn,W_Castle_Left,W_Castle_Right,B_Castle_Left,B_Castle_Right,En_Passant_Black,En_Passant_White,Board)
    