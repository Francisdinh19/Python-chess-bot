import os
import importlib.util

def load_bots(folder_path="bots"):
    bots = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(".py"):
            bot_name = filename[:-3]  # remove .py extension
            file_path = os.path.join(folder_path, filename)

            spec = importlib.util.spec_from_file_location(bot_name, file_path)
            module = importlib.util.module_from_spec(spec)

            try:
                spec.loader.exec_module(module)
                if hasattr(module, "move"):
                    bots[bot_name] = module.move
                else:
                    print(f"[WARN] Bot '{bot_name}' has no 'move' function.")
            except Exception as e:
                print(f"[ERROR] Failed to load bot '{bot_name}': {e}")
    return bots