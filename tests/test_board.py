
import unittest
from game.board import Board


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def test_initial_board(self):
        self.assertEqual(len(self.board.cells), 9)
        self.assertEqual(self.board.available_moves(), list(range(9)))

    def test_make_move(self):
        self.assertTrue(self.board.make_move(0, "X"))
        self.assertEqual(self.board.cells[0], "X")

    def test_occupied_cell(self):
        self.board.make_move(0, "X")
        self.assertFalse(self.board.make_move(0, "O"))

    def test_winner(self):
        for position in [0, 1, 2]:
            self.board.make_move(position, "X")
        self.assertEqual(self.board.check_winner(), "X")

    def test_reset(self):
        self.board.make_move(0, "X")
        self.board.reset()
        self.assertEqual(self.board.cells, [" "] * 9)


if __name__ == "__main__":
    unittest.main()
