"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Assigning number of "X"s and "O"s to zero
    x_count = 0
    o_count = 0
    
    # Searching for "X"s and "O"s and implementing their counts
    for i in range(3):
        for j in range(3):
            if board[i][j] == "X":
                x_count += 1
            if board[i][j] == "O":
                o_count += 1
                
    # Deciding which player's turn it is
    if x_count == o_count:
        return "X"
    elif x_count > o_count:
        return "O"

def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    # Creating an empty set
    possible = set()
    
    # Searching for empty spaces in the board
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible.add((i,j))
    return possible

import copy

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    try:
        # Making a deep copy of the original board
        new_board = copy.deepcopy(board)
        
        # Deciding which player's turn it is
        x_count = 0
        o_count = 0
        for i in range(3):
            for j in range(3):
                if board[i][j] == "X":
                    x_count += 1
                if board[i][j] == "O":
                    o_count += 1
        if x_count == o_count:
            turn = "X"
        elif x_count > o_count:
            turn = "O"
        
        # Checking if action is valid
        if action[0] < 0 or action[1] > 2 or action[1] < 0 or action[1] > 2:
            raise ValueError("Not in range")
        if new_board[action[0]][action[1]] != EMPTY:
            raise ValueError("Cell not empty")
        
        # Modifying the board
        new_board[action[0]][action[1]] = turn
        return new_board
     
    except:
        raise ValueError("Action is not valid!")

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Checking the rows
    for x in range(3):
        if board[x][0] == board[x][1] == board[x][2] and board[x][0] != EMPTY:
            return board[x][0]
        
    # Checking the columns
    for y in range(3):
        if board[0][y] == board[1][y] == board[2][y] and board[0][y] != EMPTY:
            return board[0][y]
        
    # Checking the diagonals
    if (board[0][0] == board[1][1] == board[2][2] or board[0][2] == board[1][1] == board[2][0]) and board[1][1] != EMPTY:
        return board[1][1]
    
    # If there is no winner, return None
    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # temp variable stores the winner if there's one, or None
    temp = winner(board)
    
    if temp == None:
        
        # Checking if the board is full
        for i in range(3):
            for j in range(3):
                if board[i][j] == EMPTY:
                    return False
    
    # Returns True if there is a winner or the board is full 
    return True

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    # temp variable stores the winner if there's one, or None
    temp = winner(board)
    
    # If X has won the game, utility is 1
    if temp == "X":
        return 1
    
    # If O has won the game, utility is -1
    elif temp == "O":
        return -1
    
    # If the game ended in a tie, utility is 0
    else:
        return 0

def max_value(board):
    
    # If the game is over, return the utility value for the final board
    if terminal(board):
        return utility(board)
    v = float("-inf")
    
    # For each possible move, get the minimum value the opponent can achieve
    for action in actions(board):
        v = max(v, min_value(result(board,action)))
    return v

def min_value(board):
    
    # If the game is over, return the utility value for the final board
    if terminal(board):
        return utility(board)
    v = float("inf")
    
    # For each possible move, get the maximum value the opponent can achieve
    for action in actions(board):
        v = min(v, max_value(result(board,action)))
    return v
    
def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    
    # If the game is over, return None
    if terminal(board):
        return None
    
    if player(board) == "X":
        v = float("-inf")
    else:
        v = float("inf")
    best = ""
    for action in actions(board):
        
        # Get the new board after taking the action
        new_board = result(board,action)
        if player(board) == "X":
            value = min_value(new_board)
            
            # If the value is better than v (current best value), update it
            if value > v:
                v = value
                best = action
        else:
            value = max_value(new_board)
            
            # If the value is better than the current best value, update it
            if value < v:
                v = value
                best = action
    return best