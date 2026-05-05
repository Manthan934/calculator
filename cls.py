import tkinter as tk

reset_display =  False

def click(event):
    global reset_display
    btn_text = event.widget.cget("text")
    current = entry.get()

    if btn_text == "C":
        # Clear the display
        entry.delete(0, tk.END)
        reset_display = False

    elif btn_text == "=":
        # Evaluate the expression
        try:
            expression = current.replace("%", "/100")
            result = eval(expression)
            # Show clean result (no .0 for whole numbers)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
            reset_display = True  # Next number press will clear display
        except ZeroDivisionError:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Cannot divide by 0")
            reset_display = True
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
            reset_display = True


    elif btn_text in ("+", "-", "*", "/"):
        # If last result shown, continue building expression
        reset_display = False
        # Prevent double operators
        if current and current[-1] not in ("+", "-", "*", "/"):
            entry.insert(tk.END, btn_text)

    elif btn_text == "%":
        # Append % symbol; handled during eval
        reset_display = False
        if current:
            entry.insert(tk.END, "%")

    elif btn_text == ".":
        # Prevent multiple dots in the same number
        reset_display = False
        # Find the last number segment
        import re
        parts = re.split(r'[+\-*/()]', current)
        last_part = parts[-1] if parts else ""
        if "." not in last_part:
            entry.insert(tk.END, ".")

    else:
        # Number or parenthesis button
        if reset_display:
            # After pressing =, typing a number starts fresh
            entry.delete(0, tk.END)
            reset_display = False
        entry.insert(tk.END, btn_text)


# ── UI ────────────────────────────────────────────────────────────────────────

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)
root.configure(bg="gray")

# Entry / display widget
entry = tk.Entry(root, bd=5, font=("Arial", 20), justify="right", width=16, bg="orange")
entry.pack(pady=5)

# Button frame
btnframe = tk.Frame(root)
btnframe.pack(padx=10, pady=10)

# Calculator buttons layout
buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    [".", "0", "%", "="],
]

for i, row in enumerate(buttons):
    for j, label in enumerate(row):
        btn = tk.Button(
            btnframe,
            text=label,
            font=("Arial", 16),
            width=3,
            height=1,
        )
        btn.grid(row=i, column=j, padx=10, pady=10)
        btn.bind("<Button-1>", click)

root.mainloop()
