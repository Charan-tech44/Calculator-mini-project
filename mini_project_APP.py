'''Mini project


What is tkinter?
tkinter is python's built-in library for creating graphical user interface (GUI) application.
it provides widgets like Windows,button,entry,label etc.
it follows an event-driven programming model(code runs when a user clicks a button)

Purpose of this program
Creates a calculator GUI
Allows user to:
    Enter number and operators
    Perform arithmetic calculations
    clear the input
uses python's eval() function to evaluate mathematical expression.s

key concept used:

concept                           Description
Tkinter widgets                   Tk,entery,button
event handling                    Button click actions
lambda functions                  passing button values
Grid layout                       positioning UI elements
exception handling                handling invalid expressions

'''
import tkinter as tk

# Button click handler
def press(v):
    entry.insert(tk.END, v)

# Clear screen
def clear():
    entry.delete(0, tk.END)

# Calculate expression
def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid Expression")

# Main window
root = tk.Tk()
root.title("Calculator")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Display screen
entry = tk.Entry(
    root,
    font=("Times New Roman", 20),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

# Button labels
buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

# Dynamic button creation
r, c = 1, 0
for b in buttons:
    cmd = calc if b == "=" else lambda x=b: press(x)
    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Calibri", 14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)

    c += 1
    if c == 4:
        r += 1
        c = 0

# Clear button (ONLY ONCE)
tk.Button(
    root,
    text="C",
    command=clear,
    font=("Calibri", 14),
    bg="#f3bf3b",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=r, column=0, columnspan=4, pady=8)

# Event loop
root.mainloop()







        
