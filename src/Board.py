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
    def put_piece(self,pos,piece):
        """put a piece at position"""
        self.board[pos[1]][pos[0]] = piece
    def erase_position(self,pos):
        self.board[pos[1]][pos[0]] = '-'