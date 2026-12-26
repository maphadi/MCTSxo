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

class MCTSNode:
    def __init__(self, state, parent=None, action=None, player=None):
        self.state = state
        self.parent = parent
        self.action = action
        self.player = player
        self.children = []
        visits = 0
        wins = 0.0
        self.untried_actions = available_actions(state)

    def is_terminal(self):
        winner = check_winner_state(self.state)
        if winner is not None:
            return winner # someone won
        elif not available_actions(self.state):
            return "draw"
        else:
            return None # still Playing
        
    def is_fully_expended(self):
        return len(self.untried_actions) == 0
    
    def expand(self):
        action = self.untried_actions.pop()
        new_state = deepcopy(self.state)

        player_to_move = get_current_player(self.state)
        new_state[action[0]][action[1]] = player_to_move

        child = MCTSNode(new_state, parent=self, player=player_to_move)
        self.children.append(child)

        return child

    def best_child(self, c=1.4):
        for child in self.children:
            if child.visits == 0:
                return child
            
        def ucb(child):
            exploit = child.wins
            
