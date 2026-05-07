from .gen_moves import *
from .Board import Board_State
from .Constants import *

class Chess_Engine():
    
    def __init__(self):
    
        self.white_piece_moves = {W_PAWN:pawn_moves,W_ROOK:rook_moves,W_KNIGHT:Knight_moves,
                        W_BISHOP:bishop_moves,W_KING:king_moves,W_QUEEN:queen_moves}
        self.black_piece_moves = {B_PAWN:pawn_moves,B_ROOK:rook_moves,B_KNIGHT:Knight_moves,
                                B_BISHOP:bishop_moves,B_KING:king_moves,B_QUEEN:queen_moves}
        
    
        
        
    def get_legal_moves(self,board: Board_State):
        """ generate the next set of moves"""
        moves = []
        
        if board.turn == WHITE:
            # scan the board for white pieces
            for x_pos in range(0,8):
                for y_pos in range(0,8):
                    piece = board.get_piece((x_pos,y_pos))
                    # if the piece is white find out what moves it can make
                    if piece in self.white_piece_moves:
                        # see what moves can be made by this piece apply the move then move check if
                        # the king is attacked then unapply the move
                        for move in self.white_piece_moves[piece]((x_pos,y_pos),WHITE,board):
                            replaced_piece = board.get_piece(move[1])
                            #apply 
                            board.put_piece(move[1],piece)
                            board.erase_position(move[0])
                            # check king safety
                            if not king_attacked(WHITE,board):
                                
                                moves.append((REGULAR_MOVE,move))
                            # unapply 
                            board.put_piece(move[0],piece)
                            board.put_piece(move[1],replaced_piece)
            # these functions check if castling is valid
            if castle_king_side(WHITE,board):
                moves.append((CASTLE_MOVE,W_KINGSIDE_CASTLE))
            if castle_queen_side(WHITE,board):
                moves.append((CASTLE_MOVE,W_QUEENSIDE_CASTLE))
            # en_passant this is a special move 
            # reminder board.en_passant_black is a black pawn exposed for a
            # en_passant attack by a white pawn
            for move in en_passant(WHITE,board):
                # apply move
                board.put_piece(move[1],W_PAWN)
                board.erase_position(move[0])
                board.erase_position(board.en_passant_black)
                # check king safety 
                if not king_attacked(WHITE,board):
                    moves.append((EN_PASSENT_MOVE,move))
                # un-apply the move
                board.put_piece(move[0],W_PAWN)
                board.put_piece(board.en_passant_black,B_PAWN)
                board.erase_position(move[1])
                
            # these are pawn promotion moves 
            # reminder move[2] represents the promoted piece chosen
            for move in promotion(WHITE,board):
                # apply move 
                replaced_piece = board.get_piece(move[1])
                board.put_piece(move[1],move[2])
                board.erase_position(move[0])
                # check king safety
                if not king_attacked(WHITE,board):
                    moves.append((PROMOTION_MOVE,move))
                # unapply the move 
                board.put_piece(move[1],replaced_piece)
                board.put_piece(move[0],W_PAWN)
    
    
    
        if board.turn == BLACK:
            
            # regular moves
            for x_pos in range(0,8):
                for y_pos in range(0,8):
                    piece = board.get_piece((x_pos,y_pos))
                    if piece in self.black_piece_moves:
                        for move in self.black_piece_moves[piece]((x_pos,y_pos),BLACK,board):
                            replaced_piece = board.get_piece(move[1])
                            #apply 
                            board.put_piece(move[1],piece)
                            board.erase_position(move[0])
                            # check king safety
                            if not king_attacked(BLACK,board):
                                moves.append((REGULAR_MOVE,move))
                            # unapply 
                            board.put_piece(move[0],piece)
                            board.put_piece(move[1],replaced_piece)
                            
            # these functions check if castling is valid
            if castle_king_side(BLACK,board):
                moves.append((CASTLE_MOVE,B_KINGSIDE_CASTLE))
            if castle_queen_side(BLACK,board):
                moves.append((CASTLE_MOVE,B_QUEENSIDE_CASTLE))
            # en_passant this is a special move 
            # reminder board.en_passant_white is a white pawn exposed for a
            # en_passant attack by a black pawn
            for move in en_passant(BLACK,board):
                # apply move
                board.put_piece(move[1],B_PAWN)
                board.erase_position(move[0])
                board.erase_position(board.en_passant_white)
                # check king safety
                if not king_attacked(BLACK,board):
                    moves.append((EN_PASSENT_MOVE,move))
                #un-apply move
                board.put_piece(move[0],B_PAWN)
                board.put_piece(board.en_passant_white,W_PAWN)
                board.erase_position(move[1])
                
            # these are pawn promotion moves 
            # reminder move[2] represents the promoted piece chosen
            for move in promotion(BLACK,board):
                replaced_piece = board.get_piece(move[1])
                board.put_piece(move[1],move[2])
                board.erase_position(move[0])
                if not king_attacked(BLACK,board):
                    moves.append((PROMOTION_MOVE,move))
                board.put_piece(move[1],replaced_piece)
                board.put_piece(move[0],B_PAWN)
        return moves
    
    def is_winner(self,board: Board_State, is_legal_move_available:bool):
        if board.turn == WHITE:
            if not is_legal_move_available: 
                if king_attacked(WHITE,board):
                    return BLACK_WINS
                else:
                    return DRAW
        else:
            if not is_legal_move_available: 
                if king_attacked(BLACK,board):
                    return WHITE_WINS
                else:
                    return DRAW
        if board.last_kill >= 50:
            return DRAW
        for key in board.state_counter:
            if board.state_counter[key] >= 3:
                return DRAW
        return IN_GAME
        
        
    