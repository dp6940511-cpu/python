import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("320x380")

# Variables
player = "X"
board = [""] * 9

# Function to check winner
def check_winner():
    win = [
        (0,1,2), (3,4,5), (6,7,8),   # Rows
        (0,3,6), (1,4,7), (2,5,8),   # Columns
        (0,4,8), (2,4,6)             # Diagonals
    ]

    for a, b, c in win:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None

# Button click function
def click(index):
    global player

    if board[index] == "":
        board[index] = player
        buttons[index].config(text=player)

        result = check_winner()

        if result == "X" or result == "O":
            messagebox.showinfo("Game Over", result + " Wins!")
            reset_game()

        elif result == "Draw":
            messagebox.showinfo("Game Over", "Match Draw!")
            reset_game()

        else:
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
    btn = tk.Button(root,
                    text="",
                    font=("Arial", 20),
                    width=5,
                    height=2,
                    command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

# Reset Button
reset = tk.Button(root,
                  text="New Game",
                  font=("Arial", 14),
                  command=reset_game)
reset.grid(row=3, column=0, columnspan=3, pady=20)

root.mainloop()