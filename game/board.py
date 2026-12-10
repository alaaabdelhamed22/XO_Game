
class Board:
    def __init__(self):
        self.cells = [" " for _ in range(9)]

    def make_move(self, position, symbol):
        if not 0 <= position < 9:
            return False
        if self.cells[position] != " ":
            return False
        if symbol not in ("X", "O"):
            return False

        self.cells[position] = symbol
        return True

    def available_moves(self):
        return [i for i, cell in enumerate(self.cells) if cell == " "]

    def check_winner(self):
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

        for a, b, c in winning_combinations:
            if self.cells[a] != " " and self.cells[a] == self.cells[b] == self.cells[c]:
                return self.cells[a]

        if " " not in self.cells:
            return "Draw"

        return None

    def reset(self):
        self.cells = [" " for _ in range(9)]
