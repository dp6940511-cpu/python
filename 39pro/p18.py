# Write a Tkinter program to develop a Tic-Tac-Toe game for two players
# import tkinter as tk

# root = tk.Tk()
# root.title("Tic-Tac-Toe")
# root.resizable(False, False)
# root.geometry("400x400")

# root.configure(bg="White")
# # root.grid_rowconfigure(0, weight=1)
# # root.grid_columnconfigure(0, weight=1)
# # root.grid_rowconfigure(1, weight=1)
# # root.grid_columnconfigure(1, weight=1)
# # root.grid_rowconfigure(2, weight=1)
# # root.grid_columnconfigure(2, weight=1)
# # root.grid_rowconfigure(3, weight=1)
# # root.grid_columnconfigure(3, weight=1)

# root.mainloop()


from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Tic-Tac-Toe")
root.geometry("320x370")

current_player = "X"
board = [""] * 9

def check_winner():
    winning_positions = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] != "":
            messagebox.showinfo("Winner", f"Player {board[a]} Wins!")
            reset_game()
            return

    if "" not in board:
        messagebox.showinfo("Draw", "Game Draw!")
        reset_game()

def button_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player
        buttons[index]["text"] = current_player
        buttons[index]["state"] = DISABLED

        check_winner()

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

def reset_game():
    global current_player, board
    current_player = "X"
    board = [""] * 9

    for button in buttons:
        button.config(text="", state=NORMAL)

buttons = []

for i in range(9):
    btn = Button(root,
                 text="",
                 font=("Arial", 20),
                 width=5,
                 height=2,
                 command=lambda i=i: button_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

reset_btn = Button(root,
                   text="Reset Game",
                   font=("Arial", 12),
                   command=reset_game)
reset_btn.grid(row=3, column=0, columnspan=3, pady=10)

root.mainloop()