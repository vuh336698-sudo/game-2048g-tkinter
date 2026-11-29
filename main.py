import tkinter as tk
from tkinter import messagebox
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
HIGHSCORE_FILE = BASE_DIR / "highscore.txt"

BG_COLORS = {
    0: "#cdc1b4",
    2: "#eee4da",
    4: "#ede0c8",
    8: "#f2b179",
    16: "#f59563",
    32: "#f67c5f",
    64: "#f65e3b",
    128: "#edcf72",
    256: "#edcc61",
    512: "#edc850",
    1024: "#edc53f",
    2048: "#edc22e",
}

TEXT_COLORS = {
    0: "#cdc1b4",
    2: "#776e65",
    4: "#776e65",
    8: "#f9f6f2",
    16: "#f9f6f2",
    32: "#f9f6f2",
    64: "#f9f6f2",
    128: "#f9f6f2",
    256: "#f9f6f2",
    512: "#f9f6f2",
    1024: "#f9f6f2",
    2048: "#f9f6f2",
}


def load_best_score():
    if HIGHSCORE_FILE.exists():
        content = HIGHSCORE_FILE.read_text(encoding="utf-8").strip()
        if content.isdigit():
            return int(content)
    return 0


def save_best_score(best):
    HIGHSCORE_FILE.write_text(str(best), encoding="utf-8")


def create_empty_board():
    board = []
    for _ in range(4):
        row = []
        for _ in range(4):
            row.append(0)
        board.append(row)
    return board


def compress(board):
    changed = False
    new_board = create_empty_board()
    for i in range(4):
        pos = 0
        for j in range(4):
            if board[i][j] != 0:
                new_board[i][pos] = board[i][j]
                if j != pos:
                    changed = True
                pos = pos + 1
    return new_board, changed


def merge(board, score):
    changed = False
    for i in range(4):
        for j in range(3):
            if board[i][j] != 0 and board[i][j] == board[i][j + 1]:
                board[i][j] = board[i][j] * 2
                board[i][j + 1] = 0
                score = score + board[i][j]
                changed = True
    return board, score, changed


def reverse(board):
    new_board = []
    for i in range(4):
        row = []
        for j in range(3, -1, -1):
            row.append(board[i][j])
        new_board.append(row)
    return new_board


def transpose(board):
    new_board = create_empty_board()
    for i in range(4):
        for j in range(4):
            new_board[j][i] = board[i][j]
    return new_board


def move_left(board, score):
    b1, c1 = compress(board)
    b2, score, c2 = merge(b1, score)
    b3, _ = compress(b2)
    return b3, score, (c1 or c2)


def move_right(board, score):
    rev = reverse(board)
    moved, score, changed = move_left(rev, score)
    return reverse(moved), score, changed


def move_up(board, score):
    trans = transpose(board)
    moved, score, changed = move_left(trans, score)
    return transpose(moved), score, changed


def move_down(board, score):
    trans = transpose(board)
    rev = reverse(trans)
    moved, score, changed = move_left(rev, score)
    return transpose(reverse(moved)), score, changed


def add_random_tile(board):
    empty_cells = []
    for i in range(4):
        for j in range(4):
            if board[i][j] == 0:
                empty_cells.append((i, j))
    if len(empty_cells) > 0:
        row, col = random.choice(empty_cells)
        board[row][col] = 2 if random.random() < 0.9 else 4


def has_2048(board):
    for i in range(4):
        for j in range(4):
            if board[i][j] == 2048:
                return True
    return False


def is_game_over(board):
    for i in range(4):
        for j in range(4):
            if board[i][j] == 0:
                return False
            if j < 3 and board[i][j] == board[i][j + 1]:
                return False
            if i < 3 and board[i][j] == board[i + 1][j]:
                return False
    return True


class Game2048GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Game 2048 - Tkinter")
        self.root.configure(bg="#faf8ef")
        self.root.resizable(False, False)

        self.score = 0
        self.best_score = load_best_score()
        self.won_shown = False

        self.build_ui()
        self.new_game()
        self.root.bind("<Key>", self.handle_key)

    def build_ui(self):
        top_frame = tk.Frame(self.root, bg="#faf8ef", pady=12, padx=16)
        top_frame.pack(fill="x")

        title_label = tk.Label(
            top_frame,
            text="2048",
            font=("Helvetica", 32, "bold"),
            fg="#776e65",
            bg="#faf8ef",
        )
        title_label.pack(side="left")

        right_box = tk.Frame(top_frame, bg="#faf8ef")
        right_box.pack(side="right")

        score_panel = tk.Frame(right_box, bg="#faf8ef")
        score_panel.pack()

        score_box = tk.Frame(score_panel, bg="#bbada0", padx=12, pady=4)
        score_box.pack(side="left", padx=(0, 6))
        tk.Label(score_box, text="SCORE", font=("Helvetica", 9, "bold"), fg="#eee4da", bg="#bbada0").pack()
        self.score_label = tk.Label(score_box, text="0", font=("Helvetica", 14, "bold"), fg="white", bg="#bbada0")
        self.score_label.pack()

        best_box = tk.Frame(score_panel, bg="#bbada0", padx=12, pady=4)
        best_box.pack(side="left")
        tk.Label(best_box, text="BEST", font=("Helvetica", 9, "bold"), fg="#eee4da", bg="#bbada0").pack()
        self.best_label = tk.Label(best_box, text=str(self.best_score), font=("Helvetica", 14, "bold"), fg="white", bg="#bbada0")
        self.best_label.pack()

        new_btn = tk.Button(
            right_box,
            text="New Game",
            font=("Helvetica", 10, "bold"),
            bg="#8f7a66",
            fg="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.new_game,
        )
        new_btn.pack(anchor="e", pady=(6, 0))

        hint_label = tk.Label(
            self.root,
            text="Phím di chuyển: Mũi tên hoặc W / A / S / D",
            font=("Helvetica", 10),
            fg="#776e65",
            bg="#faf8ef",
        )
        hint_label.pack(pady=(0, 8))

        board_frame = tk.Frame(self.root, bg="#bbada0", padx=8, pady=8)
        board_frame.pack(padx=16, pady=(0, 16))

        self.cells = []
        for i in range(4):
            row_labels = []
            for j in range(4):
                lbl = tk.Label(
                    board_frame,
                    text="",
                    width=5,
                    height=2,
                    font=("Helvetica", 24, "bold"),
                    bg="#cdc1b4",
                    fg="#776e65",
                )
                lbl.grid(row=i, column=j, padx=5, pady=5)
                row_labels.append(lbl)
            self.cells.append(row_labels)

    def new_game(self):
        self.score = 0
        self.won_shown = False
        self.board = create_empty_board()
        add_random_tile(self.board)
        add_random_tile(self.board)
        self.update_gui()

    def update_gui(self):
        if self.score > self.best_score:
            self.best_score = self.score
            save_best_score(self.best_score)

        self.score_label.config(text=str(self.score))
        self.best_label.config(text=str(self.best_score))

        for i in range(4):
            for j in range(4):
                val = self.board[i][j]
                bg = BG_COLORS.get(val, "#3c3a32")
                fg = TEXT_COLORS.get(val, "#f9f6f2")
                text_str = "" if val == 0 else str(val)
                font_size = 24 if val < 128 else (20 if val < 1024 else 16)
                self.cells[i][j].config(
                    text=text_str,
                    bg=bg,
                    fg=fg,
                    font=("Helvetica", font_size, "bold"),
                )

    def handle_key(self, event):
        key = event.keysym
        moved = False
        changed = False

        if key in ("Left", "a", "A"):
            self.board, self.score, changed = move_left(self.board, self.score)
            moved = True
        elif key in ("Right", "d", "D"):
            self.board, self.score, changed = move_right(self.board, self.score)
            moved = True
        elif key in ("Up", "w", "W"):
            self.board, self.score, changed = move_up(self.board, self.score)
            moved = True
        elif key in ("Down", "s", "S"):
            self.board, self.score, changed = move_down(self.board, self.score)
            moved = True

        if moved and changed:
            add_random_tile(self.board)
            self.update_gui()

            if has_2048(self.board) and not self.won_shown:
                self.won_shown = True
                messagebox.showinfo("Chúc mừng!", "Bạn đã tạo được ô 2048! Bạn có thể tiếp tục chơi.")
            elif is_game_over(self.board):
                messagebox.showinfo("Game Over", f"Hết nước đi rồi!\nTổng điểm của bạn: {self.score}")


if __name__ == "__main__":
    root = tk.Tk()
    app = Game2048GUI(root)
    root.mainloop()
