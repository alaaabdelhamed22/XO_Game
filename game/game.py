
from game.board import Board
from game.human_player import HumanPlayer
from game.ai_player import AIPlayer


class Game:
    def __init__(self, mode="pvp"):
        self.board = Board()
        self.mode = mode
        self.current_symbol = "X"
        self.game_over = False

        self.player_x = HumanPlayer("Player X", "X")

        if mode == "pvc":
            self.player_o = AIPlayer("Computer", "O")
        else:
            self.player_o = HumanPlayer("Player O", "O")

    def switch_turn(self):
        self.current_symbol = "O" if self.current_symbol == "X" else "X"

    def make_move(self, position):
        if self.game_over:
            return None

        if not self.board.make_move(position, self.current_symbol):
            return None

        result = self.board.check_winner()

        if result is not None:
            self.game_over = True
            return result

        self.switch_turn()
        return None

    def reset(self):
        self.board.reset()
        self.current_symbol = "X"
        self.game_over = False

    def is_ai_turn(self):
        return self.mode == "pvc" and self.current_symbol == "O"
