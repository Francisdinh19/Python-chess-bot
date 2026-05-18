import time
from game.termination import is_terminal, fetch_result
from game.gameplay import is_legal_move, make_move
from chess.chess_utils import to_pgn_movelist

def execute(bot1, bot2, initial):
    state = initial
    turn = 1
    player = 1

    while not is_terminal(state, turn):
        current_bot = bot1 if turn % 2 == 1 else bot2

        turn_start = time.time()
        move = current_bot(state, player)
        turn_end = time.time()

        # illegal move -> immediate forfeit
        if not is_legal_move(state, move, player): return str(2 - ((turn + 1) % 2)), to_pgn_movelist(state["movelist"])
        
        state = make_move(state, move, player)
        
        if turn_end - turn_start > 1:
            color = "WHITE" if player == 1 else "BLACK"
            print(f"ERROR: TIME LIMIT EXCEEDED BY {color} ON MOVE {turn//2 + turn%2}")
            return str(2 - ((turn + 1) % 2)), to_pgn_movelist(state["movelist"])
        elif turn_end - turn_start > 0.9:
            color = "WHITE" if player == 1 else "BLACK"
            print(f"WARNING: SPENT BETWEEN 0.9s AND 1s BY {color} ON MOVE {turn//2 + turn%2}")
        # print(f"{turn_end - turn_start}s spent on move")

        turn += 1
        player = 2 - (turn%2)

    result = None
    history = None

    history = to_pgn_movelist(state["movelist"]) # chess specific

    if fetch_result(state) == 'D': result = 'D'
    elif (fetch_result(state) == 'W' and turn % 2 == 0) or (fetch_result(state) == 'L' and turn % 2 == 1): result = '1'
    else: result = '2'

    return result, history
