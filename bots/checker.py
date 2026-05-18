from chess import chess_utils
import random

def move(state, player):
    opponent = 3 - player
    legal = chess_utils.get_legal_moves(state, player)

    checks = []
    not_check = []

    for move in legal:
        new_state = chess_utils.simulate_move(state, move, player)
        if chess_utils.is_check(new_state, opponent): checks.append(move)
        else: not_check.append(move)
    
    if len(checks) > 0: return random.choice(checks)
    return random.choice(not_check)


