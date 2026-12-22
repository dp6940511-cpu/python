import tkinter as tk
from tkinter import messagebox
from functools import partial



top=tk.Tk()
top.title("demo")
top.geometry("500x400")

# name=tk.Label(top, text="Enter your name : ")
# name.grid(row=0, column=0, padx=10, pady=10)

# e1=tk.Entry(top)
# e1.grid(row=0, column=1, padx=10, pady=10)

# name=tk.Label(top, text="Enter your email : ")
# name.grid(row=1, column=0, padx=10, pady=10)

# e2=tk.Entry(top)
# e2.grid(row=1, column=1, padx=10, pady=10)

# btn1=tk.Button(top, text="Click here")
# btn1.grid(row=2, column=1, padx=10, pady=10)

# name=tk.Label(top, text="Enter your name : ")
# name.place(x=50, y=50)

# e1=tk.Entry(top)
# e1.place(x=150, y=50)

# email=tk.Label(top, text="Enter your email : ")
# email.place(x=50, y=100)

# e2=tk.Entry(top)
# e2.place(x=150, y=100)

# btn1=tk.Button(top, text="Click here")
# btn1.place(x=100, y=150)


# def fun():
#     tk.messagebox.showinfo("Hello", "Blue Button clicked")

# btn1 =tk.Button(top, text = "Red",bg="red",fg="white",width=10)
# btn1.pack(side = "left")
# btn2 =tk.Button(top, text = "Green",bg="green",fg="white",width=10,height=5,activebackground="yellow")
# btn2.pack(side = "top")
# btn3 =tk.Button(top, text ="Blue",bg="blue",fg="white",padx=10,pady=10,command=fun)
# btn3.pack(side = "bottom")


# cbtn1 = tk.Checkbutton(top, text="red",fg="red")
# cbtn1.pack()
# cbtn2 = tk.Checkbutton(top, text="Green",fg="green",activebackground="orange")
# cbtn2.pack()
# cbtn3 = tk.Checkbutton(top, text="Blue",fg="blue",bg="yellow",width=10,height=3)
# cbtn3.pack()


# enty0 = tk.Entry(top,width="30",bg="blue")
# enty0.place(x=50,y=40)
# enty1 = tk.Entry(top,bg="yellow")
# enty1.place(x=50,y=70)
# enty2 = tk.Entry(top,fg="red",show="*",bg="pink")
# enty2.place(x=50,y=100)


# tframe = tk.Frame(top,width="100",height="100",bg="yellow")
# tframe.pack()
# lframe = tk.Frame(top,width="100",height="50",bg="blue")
# lframe.pack(side = "left")
# rframe = tk.Frame(top,width="100",height="50",bg="green")
# rframe.pack(side = "right")
# btn1 = tk.Button(tframe, text="Submit", fg="red")
# btn1.place(x=22,y=10) 


# lbl1 = tk.Label(top, text="Name")
# lbl1.place(x=10,y=10)
# lbl2 = tk.Label(top, text="Password", fg="red",bg="yellow")
# lbl2.place(x=10,y=40)
# lbl3 = tk.Label(top, text="Age", padx=10,pady=10,bg="green")
# lbl3.place(x=10,y=70) 


# lbl1 = tk.Label(top, text="List of Colours",fg="red",bg="yellow")
# lbl1.place(x=10,y=10)
# lb = tk.Listbox(top,height=5)
# lb.insert(1,"Red")
# lb.insert(2, "Yellow")
# lb.insert(3, "Green")
# lb.insert(4, "Blue")
# lb.place(x=10,y=30)
# lbl2 = tk.Label(top, text="List of Fruits",fg="white",bg="green") 
# lbl2.place(x=160,y=10) 
# lb1 = tk.Listbox(top,height=5)
# lb1.insert(1,"Mango")
# lb1.insert(2, "Grapes")
# lb1.insert(3, "Banana")
# lb1.insert(4, "Berry")
# lb1.place(x=160,y=30)


# radio = tk.IntVar()
# rbtn1 = tk.Radiobutton(top, text="red",variable=radio,value="1")
# rbtn1.pack()
# rbtn2 = tk.Radiobutton(top, text="Green",variable=radio,value="2")
# rbtn2.pack()
# rbtn3 = tk.Radiobutton(top, text="Blue",variable=radio,value="3")
# rbtn3.pack() 


# lbl=tk.Label(top,text="Address :",fg="red",bg="yellow")
# lbl.place(x=10,y=10)
# txt=tk.Text(top,width=15,height=5)
# txt.place(x=10,y=40)


# lbl=tk.Label(top,text="Price :",bg="yellow",fg="red")
# lbl.pack()
# scale = tk.Scale( top, from_ = 100, to = 1000, orient = "horizontal")
# scale.pack(anchor="center") 


# def fun():
#     chld = tk.Toplevel(top)
#     chld.mainloop()
# btn1 = tk.Button(top, text = "Open",width=10,command=fun)
# btn1.place(x=50,y=50)


def call_result(label_result, n1, n2):
    num1 = (n1.get())
    num2 = (n2.get())
    result = int(num1)+int(num2)
    label_result.config(text="Result is %d" % result)
    return


number1 = tk.StringVar()
number2 = tk.StringVar()
labelTitle = tk.Label(top, text="Simple Calculator").grid(row=0, column=2)
labelNum1 = tk.Label(top, text="Enter a number").grid(row=1, column=0)
labelNum2 = tk.Label(top, text="Enter another number").grid(row=2,column=0)
labelResult = tk.Label(top)
labelResult.grid(row=7, column=2)
entryNum1 = tk.Entry(top, textvariable=number1).grid(row=1, column=2)
entryNum2 = tk.Entry(top, textvariable=number2).grid(row=2, column=2)
call_result = partial(call_result, labelResult, number1, number2)
buttonCal = tk.Button(top, text="Calculate",
    command=call_result).grid(row=3, column=0)

top.mainloop()