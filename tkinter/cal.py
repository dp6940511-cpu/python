import tkinter as tk

top=tk.Tk()
top.title("calculater")
top.geometry("330x380")
top.configure(bg="black")

e1=tk.Entry(top, font=("Arial",20), justify="right", bg = "black", fg = "white")
e1.grid(row=0, column=0, columnspan=4, padx=10, pady=30)

def click(value):
    e1.insert(tk.END, value)

def clear():
    e1.delete(0, tk.END)

def calculate():
    try:
        result=eval(e1.get())
        e1.delete(0, tk.END)
        e1.insert(0, result)
    except:
        e1.delete(0, tk.END)
        e1.insert(0,"ERROR")


tk.Button(top, text="C", width=9, height=3, bg="sky blue", command=clear).grid(row=1, column=0)
tk.Button(top, text="(", width=9, height=3, command=lambda: click("("), bg = "black", fg = "white").grid(row=1, column=1)
tk.Button(top, text=")", width=9, height=3, command=lambda: click(")"), bg = "black", fg = "white").grid(row=1, column=2)
tk.Button(top, text="/", width=9, height=3, command=lambda: click("/"), bg = "black", fg = "white").grid(row=1, column=3)

tk.Button(top, text="7", width=9, height=3, command=lambda: click("7"), bg = "black", fg = "white").grid(row=2, column=0)
tk.Button(top, text="8", width=9, height=3, command=lambda: click("8"), bg = "black", fg = "white").grid(row=2, column=1)
tk.Button(top, text="9", width=9, height=3, command=lambda: click("9"), bg = "black", fg = "white").grid(row=2, column=2)
tk.Button(top, text="*", width=9, height=3, command=lambda: click("*"), bg = "black", fg = "white").grid(row=2, column=3)

tk.Button(top, text="4", width=9, height=3, command=lambda: click("4"), bg = "black", fg = "white").grid(row=3, column=0)
tk.Button(top, text="5", width=9, height=3, command=lambda: click("5"), bg = "black", fg = "white").grid(row=3, column=1)
tk.Button(top, text="6", width=9, height=3, command=lambda: click("6"), bg = "black", fg = "white").grid(row=3, column=2)
tk.Button(top, text="-", width=9, height=3, command=lambda: click("-"), bg = "black", fg = "white").grid(row=3, column=3)

tk.Button(top, text="1", width=9, height=3, command=lambda: click("1"), bg = "black", fg = "white").grid(row=4, column=0)
tk.Button(top, text="2", width=9, height=3, command=lambda: click("2"), bg = "black", fg = "white").grid(row=4, column=1)
tk.Button(top, text="3", width=9, height=3, command=lambda: click("3"), bg = "black", fg = "white").grid(row=4, column=2)
tk.Button(top, text="+", width=9, height=3, command=lambda: click("+"), bg = "black", fg = "white").grid(row=4, column=3)

tk.Button(top, text="+/-", width=9, height=3, command=lambda: click("+/-"), bg = "black", fg = "white").grid(row=5, column=0)
tk.Button(top, text="0", width=9, height=3, command=lambda: click("0"), bg = "black", fg = "white").grid(row=5, column=1)
tk.Button(top, text=".", width=9, height=3, command=lambda: click("."), bg = "black", fg = "white").grid(row=5, column=2)
tk.Button(top, text="=", width=9, height=3, command=calculate, bg = "black", fg = "white").grid(row=5, column=3)

top.mainloop()