
class Scoreboard:
    def __init__(self):
        self.scores = {"X": 0, "O": 0, "Draw": 0}

    def record_result(self, result):
        if result in self.scores:
            self.scores[result] += 1

    def reset(self):
        self.scores = {"X": 0, "O": 0, "Draw": 0}
