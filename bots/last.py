from chess import chess_utils
import random

def move(state, player):
    legal = chess_utils.get_legal_moves(state, player)
    chosen = legal[-1]
    return chosen
