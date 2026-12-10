
import unittest
from game.board import Board
from game.ai_player import AIPlayer


class TestAI(unittest.TestCase):
    def setUp(self):
        self.board = Board()
        self.ai = AIPlayer("Computer", "O")

    def test_ai_takes_winning_move(self):
        self.board.cells = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
        self.assertEqual(self.ai.get_move(self.board), 2)

    def test_ai_blocks_opponent(self):
        self.board.cells = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
        self.assertEqual(self.ai.get_move(self.board), 2)


if __name__ == "__main__":
    unittest.main()
