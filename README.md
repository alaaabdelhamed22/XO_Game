
# XO Game

A Tic-Tac-Toe desktop game built with Python, Object-Oriented Programming, and Tkinter.

## Features

- Player vs Player mode.
- Player vs Computer mode.
- AI opponent powered by the Minimax algorithm.
- Scoreboard for X wins, O wins, and draws.
- Restart rounds without losing scores.
- Reset scores with confirmation.
- Input validation to prevent invalid moves.
- Unit tests using Python unittest.

## Technologies

- Python
- Tkinter
- Object-Oriented Programming
- Minimax Algorithm
- unittest

## Project Structure

```text
XO_Game/
├── docs/
├── game/
│   ├── __init__.py
│   ├── player.py
│   ├── human_player.py
│   ├── ai_player.py
│   ├── board.py
│   ├── game.py
│   └── scoreboard.py
├── tests/
│   ├── test_board.py
│   ├── test_ai.py
│   └── test_game.py
├── ui/
│   ├── __init__.py
│   └── app.py
├── main.py
├── README.md
└── .gitignore
```

## How to Run

Make sure Python 3 is installed.

```bash
python main.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## AI Algorithm

The computer opponent uses the Minimax algorithm to evaluate possible moves and choose an optimal move.

## Author

**Alaa Mohamed**

Computer and Control Systems Engineering Student
