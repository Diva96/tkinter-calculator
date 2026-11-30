import tkinter as tk
import math
import re
from tkinter import messagebox

SAFE_EXPRESSION = re.compile(r"[0-9+\-*/(). ]+")

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Divagar Calculator")
        
        # StringVar variables for tracking calculations
        self.evalBox = tk.StringVar()
        self.txtBox = tk.StringVar()
        
        self.create_menu()
        self.create_display()
        self.create_buttons()
        
    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)
        
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu_bar.add_cascade(label="File", menu=file_menu)
        
        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menu_bar.add_cascade(label="Help", menu=help_menu)
    
    def create_display(self):
        tk.Entry(self.root, textvariable=self.evalBox, font=('Arial', 10), width=30, justify='right', state='readonly').grid(row=0, column=0, columnspan=5, pady=5)
        tk.Entry(self.root, textvariable=self.txtBox, font=('Arial', 18), width=14, justify='right', state='readonly').grid(row=1, column=0, columnspan=5, pady=5)
    
    def create_buttons(self):
        buttons = [
            "7", "8", "9", "/", "x²",
            "4", "5", "6", "*", "√x",
            "1", "2", "3", "-", "x³",
            "C", "0", "=", "+", "∛x"
        ]
        
        row_val, col_val = 2, 0
        for button in buttons:
            tk.Button(self.root, text=button, width=5, height=2, font=("Arial", 14),
                      command=lambda b=button: self.button_click(b)).grid(row=row_val, column=col_val, padx=5, pady=5)
            col_val += 1
            if col_val > 4:
                col_val = 0
                row_val += 1
    
    def button_click(self, value):
        try:
            if value == "=":
                self.calculate()
            elif value == "C":
                self.evalBox.set("")
                self.txtBox.set("")
            elif value in ["x²", "√x", "x³", "∛x"]:
                num = float(self.txtBox.get()) if self.txtBox.get() else 0
                if value == "x²":
                    result = num ** 2
                    self.evalBox.set(f"{num}²")
                elif value == "√x":
                    result = math.sqrt(num)
                    self.evalBox.set(f"√{num}")
                elif value == "x³":
                    result = num ** 3
                    self.evalBox.set(f"{num}³")
                elif value == "∛x":
                    result = num ** (1/3)
                    self.evalBox.set(f"∛{num}")
                self.txtBox.set(result)
            else:
                self.txtBox.set(self.txtBox.get() + value)
                self.evalBox.set(self.evalBox.get() + value)
        except Exception:
            self.txtBox.set("Error")
    
    def calculate(self):
        try:
            expression = self.txtBox.get()
            # Only allow numbers and arithmetic operators before evaluating
            if not SAFE_EXPRESSION.fullmatch(expression):
                raise ValueError("Invalid expression")
            result = eval(expression, {"__builtins__": {}}, {})
            self.evalBox.set(expression)
            self.txtBox.set(result)
        except Exception:
            self.txtBox.set("Error")
    
    def show_about(self):
        messagebox.showinfo("About", "Divagar Calculator\nVersion 1.0\nCreated by Divagar Yogananth")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
