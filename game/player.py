
class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    def get_move(self, board):
        raise NotImplementedError("Subclasses must implement get_move")
