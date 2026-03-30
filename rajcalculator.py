import tkinter as tk

# ---------- Calculator Logic ----------
def press(key):
    display_var.set(display_var.get() + str(key))

def clear():
    display_var.set("")

def calculate():
    try:
        result = str(eval(display_var.get()))
        display_var.set(result)
    except:
        display_var.set("Error")


# ---------- Main Window ----------
root = tk.Tk()
root.title("Rajvansh calculator")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

# ---------- Display ----------
display_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Consolas", 24),
    bg="#0b3d0b",       # dark green background
    fg="#7CFF7C",       # bright green text
    bd=10,
    relief="sunken",
    justify="right"
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# ---------- Buttons ----------
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

for (text, row, col) in buttons:
    if text == '=':
        cmd = calculate
    else:
        cmd = lambda t=text: press(t)

    tk.Button(
        root,
        text=text,
        width=5,
        height=2,
        font=("Arial", 14),
        bg="#2e2e2e",
        fg="white",
        activebackground="#4caf50",
        command=cmd
    ).grid(row=row, column=col, padx=5, pady=5)

# ---------- Clear Button ----------
tk.Button(
    root,
    text="C",
    width=22,
    height=2,
    font=("Arial", 14),
    bg="#8b0000",
    fg="white",
    command=clear
).grid(row=5, column=0, columnspan=4, padx=10, pady=10)

root.mainloop()
