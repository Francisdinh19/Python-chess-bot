import time
from core.loader import load_bots
from core.results import single_result
from user.player_bot import move as player_move

bots = load_bots()

start = time.time()

single_result(player_move, bots)

end = time.time()

print(f"Completed in {end - start}s")


