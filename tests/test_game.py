
import unittest
from game.game import Game


class TestGame(unittest.TestCase):
    def test_initial_turn(self):
        game = Game()
        self.assertEqual(game.current_symbol, "X")

    def test_switch_turn(self):
        game = Game()
        game.make_move(0)
        self.assertEqual(game.current_symbol, "O")

    def test_game_winner(self):
        game = Game()
        for position in [0, 3, 1, 4, 2]:
            game.make_move(position)
        self.assertTrue(game.game_over)

    def test_reset(self):
        game = Game()
        game.make_move(0)
        game.reset()
        self.assertEqual(game.current_symbol, "X")
        self.assertFalse(game.game_over)


if __name__ == "__main__":
    unittest.main()
