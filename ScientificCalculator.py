import tkinter as tk
from PIL import Image, ImageTk

from calculator_engine import CalculatorEngine

# =========================================================
# ENGINE
# =========================================================

engine = CalculatorEngine()

# =========================================================
# COLORS
# =========================================================

BG = "#ECEAEC"
NUMBER_BG = "#2B2B2F"
TOP_BTN = "#D8D8D8"
PURPLE = "#7B679A"
WHITE = "#FFFFFF"
BLACK = "#000000"

# =========================================================
# WINDOW
# =========================================================

root = tk.Tk()
root.title("Calculator")
root.geometry("400x550")
root.resizable(False, False)
root.configure(bg=BG)

# =========================================================
# MODE
# =========================================================

current_mode = "basic"

# =========================================================
# DISPLAY
# =========================================================

display_frame = tk.Frame(root, bg=BG)
display_frame.pack(fill="x", padx=15, pady=(10, 5))

expression_label = tk.Label(
    display_frame,
    text="",
    bg=BG,
    fg="#B68D4C",
    font=("Arial", 14),
    anchor="e"
)
expression_label.pack(fill="x")

result_label = tk.Label(
    display_frame,
    text="0",
    bg=BG,
    fg=BLACK,
    font=("Arial", 38, "bold"),
    anchor="e"
)
result_label.pack(fill="x")

# =========================================================
# MAIN FRAME
# =========================================================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack()

# =========================================================
# UPDATE DISPLAY
# =========================================================

def update_display(value):

    if value == "":
        value = "0"

    display_value = str(value)[-13:]

    expression_label.config(text=display_value)
    result_label.config(text=display_value)

# =========================================================
# BUTTON HANDLER
# =========================================================

def button_click(value):

    if value == "AC":

        result = engine.clear()
        update_display(result)

    elif value == "⌫":

        result = engine.backspace()
        update_display(result)

    elif value == "±":

        result = engine.plus_minus()
        update_display(result)

    elif value == "=":

        result = engine.evaluate()
        update_display(result)

    else:

        result = engine.append(value)
        update_display(result)

# =========================================================
# BUTTON CREATOR
# =========================================================

def create_button(parent, text, bg, fg, width=5, height=2):

    return tk.Button(
        parent,
        text=text,
        bg=bg,
        fg=fg,
        relief="flat",
        borderwidth=0,
        font=("Arial", 14, "bold"),
        activebackground=bg,
        activeforeground=fg,
        width=width,
        height=height,
        command=lambda t=text: button_click(t)
    )

# =========================================================
# BASIC FRAME
# =========================================================

basic_frame = tk.Frame(main_frame, bg=BG)

basic_layout = [
    ["AC", "±", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

for row in basic_layout:

    row_frame = tk.Frame(basic_frame, bg=BG)
    row_frame.pack(pady=4, padx=8)

    for text in row:

        if text in ["÷", "×", "-", "+", "="]:
            bg = PURPLE
            fg = WHITE

        elif text in ["AC", "±", "%"]:
            bg = TOP_BTN
            fg = BLACK

        else:
            bg = NUMBER_BG
            fg = WHITE

        width = 11 if text == "=" else 5

        btn = create_button(row_frame, text, bg, fg, width, 2)
        btn.pack(side="left", padx=3)

# =========================================================
# SCIENTIFIC FRAME
# =========================================================

scientific_frame = tk.Frame(main_frame, bg=BG)

scientific_top = [
    ["(", ")", "EXP", "EE", "AC", "⌫"],
    ["log", "ln", "x²", "²√x", "xʸ", "eˣ"],
    ["sin", "cos", "tan", "10ˣ", "1/x", "e"]
]

for row in scientific_top:

    row_frame = tk.Frame(scientific_frame, bg=BG)
    row_frame.pack(pady=2, padx=8)

    for text in row:

        if text == "⌫":
            fg = BLACK
            bg = "#B68D4C"
        else:
            bg = TOP_BTN
            fg = BLACK

        btn = create_button(row_frame, text, bg, fg, 4, 1)
        btn.pack(side="left", padx=2)

# =========================================================
# SCIENTIFIC BOTTOM
# =========================================================

scientific_bottom = [
    ["π", "±", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

for row in scientific_bottom:

    row_frame = tk.Frame(scientific_frame, bg=BG)
    row_frame.pack(fill="x", padx=8, pady=2)

    for i in range(4):
        row_frame.grid_columnconfigure(i, weight=1, uniform="col")

    for col_index, text in enumerate(row):

        bg = PURPLE if text in ["×", "-", "+", "=", "÷"] else NUMBER_BG
        fg = WHITE

        btn = tk.Button(
            row_frame,
            text=text,
            bg=bg,
            fg=fg,
            relief="flat",
            borderwidth=0,
            font=("Arial", 14, "bold"),
            activebackground=bg,
            activeforeground=fg,
            command=lambda t=text: button_click(t)
        )

        if text == "=":

            btn.grid(
                row=0,
                column=2,
                columnspan=2,
                sticky="nsew",
                padx=2,
                pady=2
            )

        else:

            btn.grid(
                row=0,
                column=col_index,
                sticky="nsew",
                padx=2,
                pady=2
            )

# =========================================================
# NAVIGATION
# =========================================================

bottom_frame_nav = tk.Frame(root, bg=BG)
bottom_frame_nav.pack(side="bottom", fill="x", pady=8)

basic_img = Image.open("basic.png").resize((28, 28))
basic_icon = ImageTk.PhotoImage(basic_img)

scientific_img = Image.open("scientific.png").resize((28, 28))
scientific_icon = ImageTk.PhotoImage(scientific_img)

# =========================================================
# SHOW MODES
# =========================================================

def show_basic():

    scientific_frame.pack_forget()
    basic_frame.pack()

def show_scientific():

    basic_frame.pack_forget()
    scientific_frame.pack()

# =========================================================
# NAV BUTTONS
# =========================================================

basic_button = tk.Button(
    bottom_frame_nav,
    text="BASIC",
    image=basic_icon,
    compound="top",
    bg=BG,
    fg=BLACK,
    command=show_basic,
    relief="flat"
)
basic_button.pack(side="left", expand=True, padx=10)

scientific_button = tk.Button(
    bottom_frame_nav,
    text="SCIENTIFIC",
    image=scientific_icon,
    compound="top",
    bg=BG,
    fg=BLACK,
    command=show_scientific,
    relief="flat"
)
scientific_button.pack(side="left", expand=True, padx=10)

# =========================================================
# START
# =========================================================

show_basic()
root.mainloop()