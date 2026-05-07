from src.Board import Board_State
from src.Chess_Engine import Chess_Engine
from src.Constants import *
# max node tightens the lower bound beta if beta becomes greater than alpha stop prune
# min node tigtens the upper bound alpha if alpha becomes less then the lower bound stop and prune

engine = Chess_Engine()
def eval(board: Board_State):
    return 0


def maximizer(game_state:Board_State,depth:int,alpha = 1,beta = 0):
    """at depth 0 this returns either a best move or a LOSE ,DRAW flag"""
    # evaluation if depth limit exceeded 
    if depth >= 7 :
        return eval(game_state)
    best_move = None
    # best moves to worst moves ordered by heuristic
    moves = engine.get_legal_moves(game_state)
    # find if the game has terminiated by draw , loss or win
    result = engine.is_winner(game_state,is_legal_move_available=(len(moves) != 0))
    # if game terminated return outcome
    if result != IN_GAME:
        return result
    
    
    for move_type,move in moves:
        if move_type == REGULAR_MOVE:
            prev_flags,reverse_move = game_state.apply_regular_move(move)
        elif move_type ==  EN_PASSENT_MOVE:
            prev_flags,reverse_move = game_state.apply_enpassant_move(move)
        elif move_type == CASTLE_MOVE:
            prev_flags,reverse_move = game_state.apply_castle_move(move)
        elif move_type == PROMOTION_MOVE: 
            prev_flags,reverse_move = game_state.apply_promotion_move(move)
        score = minimizer(game_state,depth+1,alpha,beta)
        game_state.unmake_move(prev_flags,reverse_move)
        if score > beta:
            best_move = move
            beta = score
        if beta > alpha :
            break
    if depth == 0:
        return best_move
    else:
        return beta
        

            
    
def minimizer(game_state:Board_State,depth:int,alpha = 1,beta = 0):
    # best moves to worst moves ordered by heuristic
    moves = engine.get_legal_moves(game_state)
    # find if the game has terminiated by draw , loss or win
    result = engine.is_winner(game_state,is_legal_move_available=(len(moves) != 0))
    best_move = None
    # if game terminated return outcome
    if result != IN_GAME:
        return result
    for move_type,move in moves:
        if move_type == REGULAR_MOVE:
            prev_flags,reverse_move = game_state.apply_regular_move(move)
        elif move_type ==  EN_PASSENT_MOVE:
            prev_flags,reverse_move = game_state.apply_enpassant_move(move)
        elif move_type == CASTLE_MOVE:
            prev_flags,reverse_move = game_state.apply_castle_move(move)
        elif move_type == PROMOTION_MOVE: 
            prev_flags,reverse_move = game_state.apply_promotion_move(move)
        score = maximizer(game_state,depth+1,alpha,beta)
        game_state.unmake_move(prev_flags,reverse_move)
        if score < alpha:
            alpha = score
            best_move = move
        if alpha < beta :
            break
    if depth == 0:
        return best_move
    else:
        return alpha