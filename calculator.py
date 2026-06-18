import tkinter as tk
import math

# ================= WINDOW =================
root = tk.Tk()
root.title("Calculator")
root.geometry("500x600")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

# ================= VARIABLES =================
expression = ""
display_var = tk.StringVar()

# ================= DISPLAY =================
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 32),
    justify="right",
    bg="#2d2d2d",
    fg="white",
    bd=0
)

display.pack(fill="both", padx=10, pady=15, ipady=25)

# ================= FUNCTIONS =================
def press(value):
    global expression

    if value == "e":
        expression += str(math.e)
    else:
        expression += str(value)

    display_var.set(expression)


def clear_all():
    global expression
    expression = ""
    display_var.set("")


def delete_one():
    global expression
    expression = expression[:-1]
    display_var.set(expression)


def calculate():
    global expression

    try:
        expr = expression.replace("%", "/100")
        result = str(eval(expr))

        display_var.set(result)
        expression = result

    except:
        display_var.set("Error")
        expression = ""


# ================= BUTTON STYLE =================
button_style = {
    "font": ("Arial", 18, "bold"),
    "fg": "white",
    "bd": 0,
    "width": 8,
    "height": 2
}

# ================= BUTTON FRAME =================
button_frame = tk.Frame(root, bg="#1e1e1e")
button_frame.pack(expand=True)

# ================= BUTTONS =================
buttons = [
    ["AC", "X", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["e", "0", ".", "="]
]

# ================= CREATE BUTTONS =================
for row_index, row in enumerate(buttons):

    for col_index, button_text in enumerate(row):

        # AC
        if button_text == "AC":
            bg = "#ff3b30"
            cmd = clear_all

        # Backspace
        elif button_text == "X":
            bg = "#ff9500"
            cmd = delete_one

        # Equals
        elif button_text == "=":
            bg = "#34c759"
            cmd = calculate

        # Operators
        elif button_text in ["+", "-", "*", "/", "%"]:
            bg = "#505050"
            cmd = lambda value=button_text: press(value)

        # e button
        elif button_text == "e":
            bg = "#007aff"
            cmd = lambda: press("e")

        # Numbers and decimal
        else:
            bg = "#3a3a3a"
            cmd = lambda value=button_text: press(value)

        button = tk.Button(
            button_frame,
            text=button_text,
            bg=bg,
            command=cmd,
            **button_style
        )

        button.grid(
            row=row_index,
            column=col_index,
            padx=6,
            pady=6,
            sticky="nsew"
        )

# Make buttons expand evenly
for i in range(5):
    button_frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1)

# ================= KEYBOARD SUPPORT =================
def key_press(event):
    key = event.char

    if key in "0123456789.+-*/%":
        press(key)

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        delete_one()

root.bind("<Key>", key_press)

# ================= RUN =================
root.mainloop()