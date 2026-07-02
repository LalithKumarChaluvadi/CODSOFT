"""
Minimax Algorithm with Alpha-Beta Pruning for Tic-Tac-Toe.
This module provides the core AI decision-making logic.
"""

def evaluate_board(board):
    """
    Evaluates the board state and returns a score:
    +10 if AI ('O') wins,
    -10 if Human ('X') wins,
    0 otherwise.
    """
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] and board[combo[0]] is not None:
            if board[combo[0]] == 'O':  # AI
                return 10
            elif board[combo[0]] == 'X':  # Human
                return -10
    return 0

def is_moves_left(board):
    """
    Checks if there are any empty spaces left on the board.
    """
    return any(cell is None for cell in board)

def check_winner(board):
    """
    Returns the winner ('O' or 'X') and the winning combination index if there is a winner.
    Otherwise returns (None, None).
    """
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] and board[combo[0]] is not None:
            return board[combo[0]], combo
    return None, None

def minimax(board, depth, is_maximizing, alpha=float('-inf'), beta=float('inf')):
    """
    Minimax algorithm with Alpha-Beta Pruning.
    AI ('O') is the Maximizer.
    Human ('X') is the Minimizer.
    """
    score = evaluate_board(board)

    # Base cases: Maximizer or Minimizer has won
    if score == 10:
        return score - depth  # Subtract depth to favor faster wins
    if score == -10:
        return score + depth  # Add depth to favor longer survival
    
    # Base case: No moves left (Draw)
    if not is_moves_left(board):
        return 0

    if is_maximizing:
        best_score = float('-inf')
        for i in range(9):
            if board[i] is None:
                board[i] = 'O'  # Make move
                score = minimax(board, depth + 1, False, alpha, beta)
                board[i] = None  # Undo move
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break  # Beta cut-off
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] is None:
                board[i] = 'X'  # Make move
                score = minimax(board, depth + 1, True, alpha, beta)
                board[i] = None  # Undo move
                best_score = min(best_score, score)
                beta = min(beta, best_score)
                if beta <= alpha:
                    break  # Alpha cut-off
        return best_score

def find_best_move(board):
    """
    Finds the optimal move for the AI ('O') using minimax with Alpha-Beta pruning.
    Returns the index (0-8) of the best move.
    """
    best_val = float('-inf')
    best_move = -1

    for i in range(9):
        if board[i] is None:
            board[i] = 'O'  # Make move
            move_val = minimax(board, 0, False)
            board[i] = None  # Undo move

            # Update best move
            if move_val > best_val:
                best_val = move_val
                best_move = i

    return best_move
