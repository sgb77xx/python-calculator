import tkinter as tk
import math

def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def button_clear():
    entry.delete(0, tk.END)

def button_backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

def button_equal():
    try:
        expression = entry.get()
        # Replace symbols
        expression = expression.replace("π", str(math.pi))
        expression = expression.replace("^", "**")
        expression = expression.replace("√", "math.sqrt")
        expression = expression.replace("%", "/100")
        
        # Handle functions
        expression = expression.replace("sin", "math.sin")
        expression = expression.replace("cos", "math.cos")
        expression = expression.replace("tan", "math.tan")
        expression = expression.replace("log", "math.log10")
        
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x550")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Display
entry = tk.Entry(root, width=18, font=("Arial", 24), borderwidth=0,
                 bg="#2d2d2d", fg="white", justify="right")
entry.grid(row=0, column=0, columnspan=5, padx=10, pady=15, ipady=10)

button_style = {"font": ("Arial", 12), "width": 5, "height": 2, "borderwidth": 0}

# Scientific buttons
sci_buttons = [
    ("sin", 1, 0), ("cos", 1, 1), ("tan", 1, 2), ("log", 1, 3), ("C", 1, 4),
    ("√", 2, 0), ("^", 2, 1), ("π", 2, 2), ("(", 2, 3), (")", 2, 4),
]

for (text, row, col) in sci_buttons:
    if text == "C":
        btn = tk.Button(root, text=text, bg="#ff5555", fg="white",
                        command=button_clear, **button_style)
    else:
        btn = tk.Button(root, text=text, bg="#3d3d3d", fg="white",
                        command=lambda t=text: button_click(t), **button_style)
    btn.grid(row=row, column=col, padx=3, pady=3)

# Number and operator buttons
num_buttons = [
    ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("/", 3, 3), ("⌫", 3, 4),
    ("4", 4, 0), ("5", 4, 1), ("6", 4, 2), ("*", 4, 3), ("%", 4, 4),
    ("1", 5, 0), ("2", 5, 1), ("3", 5, 2), ("-", 5, 3), ("=", 5, 4),
    ("0", 6, 0), (".", 6, 1), ("+", 6, 2),
]

for (text, row, col) in num_buttons:
    if text == "=":
        btn = tk.Button(root, text=text, bg="#ff9500", fg="white",
                        command=button_equal, **button_style)
        btn.grid(row=row, column=col, rowspan=2, padx=3, pady=3, sticky="nsew")
    elif text == "⌫":
        btn = tk.Button(root, text=text, bg="#555555", fg="white",
                        command=button_backspace, **button_style)
        btn.grid(row=row, column=col, padx=3, pady=3)
    elif text in ["/", "*", "-", "+"]:
        btn = tk.Button(root, text=text, bg="#ff9500", fg="white",
                        command=lambda t=text: button_click(t), **button_style)
        btn.grid(row=row, column=col, padx=3, pady=3)
    else:
        btn = tk.Button(root, text=text, bg="#4a4a4a", fg="white",
                        command=lambda t=text: button_click(t), **button_style)
        btn.grid(row=row, column=col, padx=3, pady=3)

root.mainloop()