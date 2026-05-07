import tkinter as tk
from tkinter import font
from typing import Optional


class Calculator:
    """A simple calculator application using Tkinter."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        self.current_input: str = ""
        self.total_expression: str = ""
        self.result_var = tk.StringVar(value="0")

        self._setup_fonts()
        self._create_widgets()
        self._bind_keys()

    def _setup_fonts(self) -> None:
        self.display_font = font.Font(family="Helvetica", size=20)
        self.button_font = font.Font(family="Helvetica", size=14)

    def _create_widgets(self) -> None:
        display_frame = tk.Frame(self.root, height=80)
        display_frame.pack(fill="both")
        display_frame.pack_propagate(False)

        tk.Label(
            display_frame,
            textvariable=self.result_var,
            anchor="e",
            font=self.display_font,
            padx=10,
            bg="black",
            fg="white",
        ).pack(fill="both", expand=True)

        button_frame = tk.Frame(self.root)
        button_frame.pack(fill="both", expand=True)

        buttons = [
            ("C", 0, 0, "red"), ("←", 0, 1, "gray"), ("%", 0, 2, "gray"), ("÷", 0, 3, "orange"),
            ("7", 1, 0, "darkgray"), ("8", 1, 1, "darkgray"), ("9", 1, 2, "darkgray"), ("×", 1, 3, "orange"),
            ("4", 2, 0, "darkgray"), ("5", 2, 1, "darkgray"), ("6", 2, 2, "darkgray"), ("-", 2, 3, "orange"),
            ("1", 3, 0, "darkgray"), ("2", 3, 1, "darkgray"), ("3", 3, 2, "darkgray"), ("+", 3, 3, "orange"),
            ("0", 4, 0, "darkgray", 2), (".", 4, 2, "darkgray"), ("=", 4, 3, "orange"),
        ]

        for btn in buttons:
            text, row, col, color = btn[:4]
            colspan = btn[4] if len(btn) > 4 else 1
            self._create_button(button_frame, text, row, col, color, colspan)

    def _create_button(
        self, parent: tk.Frame, text: str, row: int, col: int, color: str, colspan: int = 1
    ) -> None:
        action = lambda t=text: self._on_button_click(t)
        btn = tk.Button(
            parent,
            text=text,
            font=self.button_font,
            bg=color,
            fg="white" if color in ("red", "orange") else "black",
            relief="flat",
            command=action,
        )
        btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=1, pady=1)

        for i in range(5):
            parent.rowconfigure(i, weight=1)
        for i in range(4):
            parent.columnconfigure(i, weight=1)

    def _bind_keys(self) -> None:
        self.root.bind("<Key>", self._on_key_press)
        self.root.focus_set()

    def _on_key_press(self, event: tk.Event) -> None:
        char = event.char
        if char.isdigit() or char in ".":
            self._on_button_click(char)
        elif char in "+-*/":
            self._on_button_click("÷" if char == "/" else "×" if char == "*" else char)
        elif char == "=" or event.keysym == "Return":
            self._calculate()
        elif char == "c" or char == "C":
            self._clear()
        elif event.keysym == "BackSpace":
            self._backspace()

    def _on_button_click(self, char: str) -> None:
        if char == "C":
            self._clear()
        elif char == "←":
            self._backspace()
        elif char == "%":
            self._percentage()
        elif char == "=":
            self._calculate()
        elif char in "+-×÷":
            self._add_operator(char)
        else:
            self._add_digit(char)

    def _clear(self) -> None:
        self.current_input = ""
        self.total_expression = ""
        self.result_var.set("0")

    def _backspace(self) -> None:
        self.current_input = self.current_input[:-1]
        self.result_var.set(self.current_input or "0")

    def _percentage(self) -> None:
        try:
            value = float(self.current_input or "0")
            self.current_input = str(value / 100)
            self.result_var.set(self.current_input[:10])
        except ValueError:
            self.result_var.set("Error")

    def _add_digit(self, digit: str) -> None:
        if self.current_input == "0" and digit != ".":
            self.current_input = digit
        else:
            self.current_input += digit
        self.result_var.set(self.current_input[:10])

    def _add_operator(self, op: str) -> None:
        if self.current_input:
            self.total_expression += self.current_input + f" {op} "
            self.current_input = ""
        self.result_var.set("0")

    def _calculate(self) -> None:
        try:
            expression = (self.total_expression + self.current_input).replace("×", "*").replace("÷", "/")
            if not expression:
                return
            result = eval(expression, {"__builtins__": {}}, {})
            self.result_var.set(str(result)[:10])
            self.current_input = str(result)
            self.total_expression = ""
        except (ZeroDivisionError, SyntaxError, ValueError):
            self.result_var.set("Error")
            self.current_input = ""
            self.total_expression = ""


def main() -> None:
    root = tk.Tk()
    Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
