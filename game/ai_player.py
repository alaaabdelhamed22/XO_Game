
from game.player import Player


class AIPlayer(Player):
    def get_move(self, board):
        return self.best_move(board)

    def best_move(self, board):
        best_score = float("-inf")
        move = None

        for position in board.available_moves():
            board.cells[position] = self.symbol
            score = self.minimax(board, False)
            board.cells[position] = " "

            if score > best_score:
                best_score = score
                move = position

        return move

    def minimax(self, board, is_maximizing):
        winner = board.check_winner()

        if winner == self.symbol:
            return 1
        if winner == "Draw":
            return 0
        if winner is not None:
            return -1

        if is_maximizing:
            best_score = float("-inf")

            for position in board.available_moves():
                board.cells[position] = self.symbol
                score = self.minimax(board, False)
                board.cells[position] = " "
                best_score = max(score, best_score)

            return best_score

        else:
            opponent = "O" if self.symbol == "X" else "X"
            best_score = float("inf")

            for position in board.available_moves():
                board.cells[position] = opponent
                score = self.minimax(board, True)
                board.cells[position] = " "
                best_score = min(score, best_score)

            return best_score
