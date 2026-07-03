from tkinter import *

# ---------------- Functions ---------------- #

def click(value):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(END, current + str(value))

def clear():
    entry.delete(0, END)

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)

        # History Add
        history.insert(END, f"{expression} = {result}")

        entry.delete(0, END)
        entry.insert(END, str(result))

    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

def clear_history():
    history.delete(0, END)

# ---------------- Window ---------------- #

root = Tk()
root.title("Advanced Calculator")
root.geometry("700x550")
root.configure(bg="#1E1E2F")
root.resizable(False, False)

# ---------------- Entry ---------------- #

entry = Entry(
    root,
    font=("Arial",24,"bold"),
    bd=8,
    relief=RIDGE,
    justify="right",
    bg="white",
    fg="black"
)

entry.grid(row=0,column=0,columnspan=4,padx=10,pady=10,ipadx=8,ipady=15,sticky="nsew")

# ---------------- Buttons ---------------- #

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "C","0","=","+"
]

row = 1
col = 0

for button in buttons:

    if button == "=":
        bg = "#28A745"
        cmd = calculate

    elif button == "C":
        bg = "#DC3545"
        cmd = clear

    elif button in ["+","-","*","/"]:
        bg = "#FF8C00"
        cmd = lambda x=button: click(x)

    else:
        bg = "#2D3E50"
        cmd = lambda x=button: click(x)

    Button(
        root,
        text=button,
        font=("Arial",18,"bold"),
        width=5,
        height=2,
        bg=bg,
        fg="white",
        activebackground="#FFD700",
        activeforeground="black",
        command=cmd
    ).grid(row=row,column=col,padx=5,pady=5,sticky="nsew")

    col += 1

    if col > 3:
        col = 0
        row += 1

# ---------------- History ---------------- #

Label(
    root,
    text="Calculation History",
    font=("Arial",16,"bold"),
    bg="#1E1E2F",
    fg="white"
).grid(row=0,column=4,padx=15,pady=5)

history = Listbox(
    root,
    width=28,
    height=18,
    font=("Consolas",12),
    bg="white",
    fg="black"
)

history.grid(row=1,column=4,rowspan=4,padx=15,pady=5)

Button(
    root,
    text="Clear History",
    font=("Arial",12,"bold"),
    bg="#C82333",
    fg="white",
    command=clear_history
).grid(row=5,column=4,pady=10)

# ---------------- Grid ---------------- #

for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for j in range(5):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()