import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Number Puzzle Game")

# Puzzle numbers (8 + one blank)
numbers = list(range(1, 9)) + [""]
random.shuffle(numbers)

player = 1

# Check if puzzle is solved
def check_win():
    if numbers == [1,2,3,4,5,6,7,8,""]:
        messagebox.showinfo("Winner", f"Player {player} Wins!")

# Move tile
def move(index):
    global player

    blank = numbers.index("")

    # Valid moves
    if (index == blank-1 and blank%3 != 0) or \
       (index == blank+1 and index%3 != 0) or \
       (index == blank-3) or \
       (index == blank+3):

        numbers[blank], numbers[index] = numbers[index], numbers[blank]
        update_buttons()
        check_win()

        # Change player
        if player == 1:
            player = 2
        else:
            player = 1

# Update buttons
def update_buttons():
    for i in range(9):
        buttons[i]["text"] = numbers[i]

buttons = []

# Create buttons
for i in range(9):
    btn = tk.Button(root,
                    text=numbers[i],
                    width=6,
                    height=3,
                    font=("Arial",16),
                    command=lambda i=i: move(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

update_buttons()

root.mainloop()