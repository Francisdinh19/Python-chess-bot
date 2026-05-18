from core.engine import execute
from game.utils import initial

def single_result(player_fn, bots, player_name="player"):
    print(f"Opponents: {list(bots.keys())}\n")

    for bot_name, bot_fn in bots.items():
        for i in range(2):
            if i % 2 == 0:
                white_fn, black_fn = player_fn, bot_fn
                white_name, black_name = player_name, bot_name
            else:
                white_fn, black_fn = bot_fn, player_fn
                white_name, black_name = bot_name, player_name

            match, history = execute(white_fn, black_fn, initial)

            result = "Draw"
            if match == '1': result = "White won"
            elif match == '2': result = "Black won"

            print(f"White: {white_name}\nBlack: {black_name}\nMoves:\n{history}\nResult: {result}\n")
