"""
Game state manager for Tic-Tac-Toe.
This module handles state, turns, scores, and rules.
"""

from minimax import find_best_move, check_winner, is_moves_left

class TicTacToeGame:
    def __init__(self):
        self.reset_scores()
        self.reset_game()

    def reset_game(self):
        """Resets the board and game status but preserves scores."""
        self.board = [None] * 9
        self.current_turn = 'X'  # 'X' always goes first
        self.winner = None
        self.winning_line = None
        self.game_over = False
        self.ai_thinking = False

    def reset_scores(self):
        """Resets the scoreboard."""
        self.scores = {
            'X': 0,      # Human (or starting player)
            'O': 0,      # AI
            'Draws': 0
        }

    def make_move(self, index):
        """
        Attempts to place a symbol at the specified index.
        Returns True if the move was successful, False otherwise.
        """
        if self.game_over or self.board[index] is not None:
            return False

        # Place the mark
        self.board[index] = self.current_turn
        
        # Check if the game is over after this move
        self._update_game_status()
        
        if not self.game_over:
            # Switch turn
            self.current_turn = 'O' if self.current_turn == 'X' else 'X'
        
        return True

    def make_ai_move(self):
        """
        Calculates and applies the best move for the AI ('O').
        """
        if self.game_over or self.current_turn != 'O':
            return False

        best_move = find_best_move(self.board)
        if best_move != -1:
            self.board[best_move] = 'O'
            self._update_game_status()
            
            if not self.game_over:
                self.current_turn = 'X'
            return True
        return False

    def _update_game_status(self):
        """Checks for win/draw conditions and updates state/scores."""
        winner, winning_combo = check_winner(self.board)
        
        if winner:
            self.winner = winner
            self.winning_line = winning_combo
            self.game_over = True
            self.scores[winner] += 1
        elif not is_moves_left(self.board):
            self.winner = 'Draw'
            self.game_over = True
            self.scores['Draws'] += 1
