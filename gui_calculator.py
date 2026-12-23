import tkinter as tk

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
        # Replace % with /100 for percentage
        expression = expression.replace("%", "/100")
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Create main window
root = tk.Tk()
root.title("Improved Graphical Calculator")
root.geometry("340x480")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Entry (display)
entry = tk.Entry(root, width=15, font=("Arial", 28), borderwidth=0,
                 bg="#2d2d2d", fg="white", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=15, pady=20, ipady=15)

# Button style
button_style = {
    "font": ("Arial", 16),
    "width": 5,
    "height": 2,
    "borderwidth": 0
}

# Create buttons
buttons = [
    ("C", 1, 0, "#ff5555"), ("⌫", 1, 1, "#3d3d3d"), ("%", 1, 2, "#3d3d3d"), ("/", 1, 3, "#ff9500"),
    ("7", 2, 0, "#4a4a4a"), ("8", 2, 1, "#4a4a4a"), ("9", 2, 2, "#4a4a4a"), ("*", 2, 3, "#ff9500"),
    ("4", 3, 0, "#4a4a4a"), ("5", 3, 1, "#4a4a4a"), ("6", 3, 2, "#4a4a4a"), ("-", 3, 3, "#ff9500"),
    ("1", 4, 0, "#4a4a4a"), ("2", 4, 1, "#4a4a4a"), ("3", 4, 2, "#4a4a4a"), ("+", 4, 3, "#ff9500"),
    ("0", 5, 0, "#4a4a4a"), (".", 5, 1, "#4a4a4a"), ("=", 5, 2, "#ff9500"),
]

for (text, row, col, color) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, bg=color, fg="white",
                        command=button_equal, **button_style)
        btn.grid(row=row, column=col, columnspan=2, padx=5, pady=5, sticky="nsew")
    elif text == "C":
        btn = tk.Button(root, text=text, bg=color, fg="white",
                        command=button_clear, **button_style)
        btn.grid(row=row, column=col, padx=5, pady=5)
    elif text == "⌫":
        btn = tk.Button(root, text=text, bg=color, fg="white",
                        command=button_backspace, **button_style)
        btn.grid(row=row, column=col, padx=5, pady=5)
    else:
        btn = tk.Button(root, text=text, bg=color, fg="white",
                        command=lambda t=text: button_click(t), **button_style)
        btn.grid(row=row, column=col, padx=5, pady=5)

# Make the equal button wider
root.grid_columnconfigure(2, weight=1)

root.mainloop()