import torch
import numpy as np
import chess.pgn
from src.Constants import *

def transform(board:chess.Board):
    for i,square in enumerate(chess.SQUARES): 
        piece = board.piece_at(square)
        if piece is None:
            continue
        piece = piece.__str__()
        # ours pawn = 0 , rook = 1 , knight = 2 , bishop = 3, queen = 4, king = 5
        # opponent pawn = 6 rook = 7, knight = 8 , bishop = 9, queen = 10, king = 11
        # if white
        
        feature_map = np.zeros((12,8,8),dtype=np.float32)
        row = 7-(i//8) if board.turn else (i//8) # on our turn our pieces are always at the bottom
        col = i%8
        plane = WHITE_PLANE[piece] if board.turn else BLACK_PLANE[piece]
        feature_map[plane][row][col] = 1
    return feature_map
        
            
            
                
                
            
        

def board_generator(file_pointer,chunk_size, min_elo=1800, transform=transform):
    
    i = 0
    X = []
    Y = []
    while i <chunk_size:
        print(i)
        #print(i)
        game = chess.pgn.read_game(file_pointer)
        if game is None :
            break
        white_elo = int(game.headers.get("WhiteElo",0))
        black_elo = int(game.headers.get("BlackElo",0))
        if white_elo < min_elo or black_elo < min_elo:
            continue
        
        
        board = game.board()
    
        for move in game.mainline_moves():
            if game.headers["Result"] == "1-0":
                if board.turn:
                    Y.append(1)
                else:
                    Y.append(0)
            elif game.headers["Result"] == "0-1":
                if board.turn:
                    Y.append(0)
                else:
                    Y.append(0)
            elif game.headers["Result"] == "1/2-1/2":
                Y.append(0.5)
            X.append(transform(board))
                    
            board.push(move) 
        i += 1
    X = np.stack(X)
    Y = np.array(Y)
    return X,Y
            