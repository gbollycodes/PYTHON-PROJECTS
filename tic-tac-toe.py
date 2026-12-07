def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
        
def is_valid_move(board, row, col):
    if 0 <= row < 3 and 0 <= col < 3:
        return board[row][col] == " "
    return False

def make_move(board, row, col, player):
    board[row][col] = player
    
def check_win(board, player):
    for row in board:
        if all(col == player for col in row):
            return True
        
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
        
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    
    return False                   

board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "],
]