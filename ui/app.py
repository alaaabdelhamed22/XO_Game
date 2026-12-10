
import tkinter as tk
from tkinter import messagebox

from game.game import Game
from game.scoreboard import Scoreboard


class XOApp:
    def __init__(self, root):
        self.root = root
        self.root.title("XO Game")
        self.root.geometry("430x750")
        self.root.resizable(False, False)
        self.root.configure(bg="#101827")

        self.scoreboard = Scoreboard()
        self.game = None
        self.buttons = []

        self.show_menu()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_menu(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="TIC TAC TOE",
            font=("Arial", 30, "bold"),
            fg="#38BDF8",
            bg="#101827"
        ).pack(pady=(70, 15))

        tk.Label(
            self.root,
            text="Choose Game Mode",
            font=("Arial", 16),
            fg="white",
            bg="#101827"
        ).pack(pady=20)

        self.create_button(
            "Player vs Player",
            lambda: self.start_game("pvp")
        )

        self.create_button(
            "Player vs Computer",
            lambda: self.start_game("pvc")
        )

    def create_button(self, text, command, parent=None):
        parent = parent or self.root

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 14, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=20,
            pady=12
        )

        button.pack(pady=10)
        return button

    def start_game(self, mode):
        self.game = Game(mode)
        self.show_game()

    def show_game(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="TIC TAC TOE",
            font=("Arial", 25, "bold"),
            fg="#38BDF8",
            bg="#101827"
        ).pack(pady=15)

        self.status_label = tk.Label(
            self.root,
            text="Player X's turn",
            font=("Arial", 16, "bold"),
            fg="white",
            bg="#101827"
        )

        self.status_label.pack(pady=10)

        board_frame = tk.Frame(
            self.root,
            bg="#101827"
        )

        board_frame.pack(pady=15)

        self.buttons = []

        for i in range(9):
            button = tk.Button(
                board_frame,
                text=" ",
                font=("Arial", 28, "bold"),
                width=4,
                height=2,
                bg="#263449",
                fg="white",
                activebackground="#334155",
                relief="flat",
                command=lambda pos=i: self.handle_move(pos)
            )

            button.grid(
                row=i // 3,
                column=i % 3,
                padx=5,
                pady=5
            )

            self.buttons.append(button)

        score_frame = tk.Frame(
            self.root,
            bg="#101827"
        )

        score_frame.pack(pady=12)

        self.score_label = tk.Label(
            score_frame,
            text="",
            font=("Arial", 12, "bold"),
            fg="#CBD5E1",
            bg="#101827"
        )

        self.score_label.pack()

        self.update_score()

        controls = tk.Frame(
            self.root,
            bg="#101827"
        )

        controls.pack(pady=12)

        tk.Button(
            controls,
            text="New Round",
            command=self.new_round,
            font=("Arial", 11, "bold"),
            bg="#16A34A",
            fg="white",
            relief="flat",
            padx=12,
            pady=8
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            controls,
            text="Reset Scores",
            command=self.reset_scores,
            font=("Arial", 11, "bold"),
            bg="#DC2626",
            fg="white",
            relief="flat",
            padx=12,
            pady=8
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            self.root,
            text="Back to Menu",
            command=self.show_menu,
            font=("Arial", 10),
            bg="#475569",
            fg="white",
            relief="flat",
            padx=12,
            pady=7
        ).pack(pady=8)

    def handle_move(self, position):
        if self.game.game_over or self.game.is_ai_turn():
            return

        result = self.game.make_move(position)

        if result is None and self.game.board.cells[position] == " ":
            return

        self.update_board()

        if result is not None:
            self.finish_round(result)
            return

        if self.game.is_ai_turn():
            self.status_label.config(
                text="Computer is thinking..."
            )

            self.root.after(350, self.play_ai)

        else:
            self.update_status()

    def play_ai(self):
        if self.game.game_over:
            return

        ai = self.game.player_o
        position = ai.get_move(self.game.board)

        result = self.game.make_move(position)

        self.update_board()

        if result is not None:
            self.finish_round(result)
        else:
            self.update_status()

    def update_board(self):
        for i, symbol in enumerate(self.game.board.cells):
            self.buttons[i].config(
                text=symbol,
                fg="#38BDF8" if symbol == "X" else "#FBBF24"
            )

    def update_status(self):
        if self.game.is_ai_turn():
            self.status_label.config(
                text="Computer's turn"
            )
        else:
            self.status_label.config(
                text=f"Player {self.game.current_symbol}'s turn"
            )

    def update_score(self):
        scores = self.scoreboard.scores

        self.score_label.config(
            text=f"X Wins: {scores['X']}     "
                 f"O Wins: {scores['O']}     "
                 f"Draws: {scores['Draw']}"
        )

    def finish_round(self, result):
        self.game.game_over = True

        self.scoreboard.record_result(result)
        self.update_score()

        if result == "Draw":
            message = "It's a Draw!"

        elif result == "O" and self.game.mode == "pvc":
            message = "Computer Wins!"

        else:
            message = f"Player {result} Wins!"

        self.status_label.config(text=message)

        messagebox.showinfo(
            "Game Over",
            message
        )

    def new_round(self):
        self.game.reset()
        self.update_board()
        self.update_status()

    def reset_scores(self):
        confirm = messagebox.askyesno(
            "Reset Scores",
            "Are you sure you want to reset all scores?"
        )

        if confirm:
            self.scoreboard.reset()
            self.update_score()


def run_app():
    root = tk.Tk()
    XOApp(root)
    root.mainloop()
