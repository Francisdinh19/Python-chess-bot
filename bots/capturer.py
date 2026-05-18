from chess import chess_utils
import random

def move(state, player):
    legal = chess_utils.get_legal_moves(state, player)

    captures = []
    not_capture = []

    for move in legal:
        new_state = chess_utils.simulate_move(state, move, player)
        if chess_utils.count_pieces(new_state["board"]) < chess_utils.count_pieces(state["board"]): captures.append(move)
        else: not_capture.append(move)
    
    if len(captures) > 0: return random.choice(captures)
    return random.choice(not_capture)


