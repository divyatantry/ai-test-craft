## This file contains all the File input output operations

import os

def load_prompt_template():
    base_path = os.path.dirname(os.path.dirname(__file__))  # go up from utils/ to project root
    prompt_path = os.path.join(base_path, "config", "input_prompt.txt")

    with open(prompt_path, "r") as f:
        return f.read()