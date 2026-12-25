import math 
import random
from copy import deepcopy

BOARD_SIZE = 3

def check_winner_state(state):
    for i in range(BOARD_SIZE):
        if state[i][0] == state[i][1] == state[i][2] != 0:
            return state[i][0]
        if state[0][i] == state[1][i] == state[2][i]!= 0:
            return state[0][i]
        
    if state[0][0] == state[1][1] == state[2][2] != 0:
        return state[0][0]
    if state[0][2] == state[1][1] == state[2][0] != 0:
        return state[0][2]
    return None

# All empty cells
def available_actions(state):
    empty = []
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if state[i][j] == 0:
                empty.append((i,j))
    return empty

def get_current_player(state):
    x_count = 0
    o_count = 0

    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if state[i][j] == 1:
                x_count += 1
            elif state[i][j]:
                o_count += 1
    
    return 1 if x_count == o_count else 2

