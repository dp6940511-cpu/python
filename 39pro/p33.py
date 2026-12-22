import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("Tic-Tac-Toe")

# Variables
player = "X"
board = [""] * 9

# Check winner
def cw():
    wp = [(0,1,2), (3,4,5), (6,7,8),(0,3,6), (1,4,7), (2,5,8),(0,4,8), (2,4,6)]

    for a, b, c in wp:
        if board[a] == board[b] == board[c] != "":
            messagebox.showinfo("Winner", f"Player {board[a]} Wins!")
            reset_game()
            return

    if "" not in board:
        messagebox.showinfo("Draw", "Match Draw!")
        reset_game()

# Button click
def c(index):
    global player

    if board[index] == "":
        board[index] = player
        buttons[index]["text"] = player

        cw()

        if player == "X":
            player = "O"
        else:
            player = "X"

# Reset game
def reset_game():
    global player, board
    player = "X"
    board = [""] * 9

    for button in buttons:
        button.config(text="")

# Create buttons
buttons = []

for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 20),
        width=5,
        height=2,
        command=lambda i=i: c(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()