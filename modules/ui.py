
import tkinter as tk
from tkinter import messagebox

from .calculator import Calculator
from .memory import CalculatorMemory
from .history import CalculationHistory


class SmartCalcUI:

    def __init__(self, root):

        self.root = root

        self.calculator = Calculator()
        self.memory = CalculatorMemory()
        self.history = CalculationHistory()

        self.current_input = ""
        self.first_number = None
        self.operator = None
        self.reset_display = False

        self.BG = "#1E1E2E"
        self.DISPLAY_BG = "#181825"
        self.NUMBER_BG = "#313244"
        self.OPERATOR_BG = "#45475A"
        self.MEMORY_BG = "#585B70"
        self.EQUAL_BG = "#89B4FA"
        self.TEXT_COLOR = "#FFFFFF"

        self.root.title("SmartCalc")
        self.root.geometry("420x680")
        self.root.resizable(False, False)
        self.root.configure(bg=self.BG)

        self.create_interface()

        self.root.bind("<Key>", self.keyboard_input)
        self.root.focus_set()

    # =================================
    # NUMBER FORMATTING
    # =================================

    def format_number(self, number):

        if number == int(number):
            return f"{int(number):,}"

        return f"{number:,.8f}".rstrip("0").rstrip(".")

    def update_display(self):

        if not self.current_input:
            self.display.config(text="0")
            return

        try:

            number = float(self.current_input)

            self.display.config(
                text=self.format_number(number)
            )

        except ValueError:

            self.display.config(text=self.current_input)

    def update_memory_indicator(self):

        if self.memory.initialized:
            self.memory_indicator.config(text="M")
        else:
            self.memory_indicator.config(text="")

    # =================================
    # INTERFACE
    # =================================

    def create_interface(self):

        self.display_frame = tk.Frame(
            self.root,
            bg=self.DISPLAY_BG
        )

        self.display_frame.pack(
            fill="x",
            padx=12,
            pady=12
        )

        self.memory_indicator = tk.Label(
            self.display_frame,
            text="",
            font=("Arial", 10, "bold"),
            bg=self.DISPLAY_BG,
            fg="#A6E3A1",
            anchor="w"
        )

        self.memory_indicator.pack(
            fill="x",
            padx=12,
            pady=(8, 0)
        )

        self.expression_label = tk.Label(
            self.display_frame,
            text="",
            font=("Arial", 14),
            bg=self.DISPLAY_BG,
            fg="#A6ADC8",
            anchor="e"
        )

        self.expression_label.pack(
            fill="x",
            padx=12,
            pady=5
        )

        self.display = tk.Label(
            self.display_frame,
            text="0",
            font=("Arial", 32, "bold"),
            bg=self.DISPLAY_BG,
            fg=self.TEXT_COLOR,
            anchor="e"
        )

        self.display.pack(
            fill="x",
            padx=12,
            pady=(5, 10)
        )

        # History button

        history_button = tk.Button(
            self.display_frame,
            text="View History",
            bg=self.OPERATOR_BG,
            fg=self.TEXT_COLOR,
            relief="flat",
            command=self.show_history
        )

        history_button.pack(
            fill="x",
            padx=12,
            pady=(0, 10)
        )

        # Memory buttons

        memory_frame = tk.Frame(
            self.root,
            bg=self.BG
        )

        memory_frame.pack(
            fill="x",
            padx=12,
            pady=4
        )

        memory_buttons = ["MC", "MR", "MS", "M+", "M-"]

        for col, value in enumerate(memory_buttons):

            memory_frame.columnconfigure(col, weight=1)

            tk.Button(
                memory_frame,
                text=value,
                font=("Arial", 11, "bold"),
                bg=self.MEMORY_BG,
                fg=self.TEXT_COLOR,
                relief="flat",
                command=lambda v=value: self.button_click(v)
            ).grid(
                row=0,
                column=col,
                sticky="nsew",
                padx=2,
                pady=4
            )

        # Main calculator buttons

        button_frame = tk.Frame(
            self.root,
            bg=self.BG
        )

        button_frame.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=5
        )

        buttons = [
            ["AC", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="]
        ]

        for row_index, row in enumerate(buttons):

            button_frame.rowconfigure(
                row_index,
                weight=1
            )

            for col_index, value in enumerate(row):

                button_frame.columnconfigure(
                    col_index,
                    weight=1
                )

                if value in [
                    "÷", "×", "-", "+",
                    "%", "AC", "⌫"
                ]:

                    color = self.OPERATOR_BG

                elif value == "=":

                    color = self.EQUAL_BG

                else:

                    color = self.NUMBER_BG

                text_color = (
                    "#1E1E2E"
                    if value == "="
                    else self.TEXT_COLOR
                )

                tk.Button(
                    button_frame,
                    text=value,
                    font=("Arial", 15, "bold"),
                    bg=color,
                    fg=text_color,
                    activebackground="#74C7EC",
                    relief="flat",
                    cursor="hand2",
                    command=lambda v=value: self.button_click(v)
                ).grid(
                    row=row_index,
                    column=col_index,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

    # =================================
    # NUMBER INPUT
    # =================================

    def number_click(self, number):

        if self.reset_display:

            self.current_input = ""
            self.reset_display = False

        if number == "." and "." in self.current_input:
            return

        if number == "." and not self.current_input:
            self.current_input = "0"

        if "." in self.current_input:

            decimal_part = self.current_input.split(".")[1]

            if len(decimal_part) >= 8:
                return

        if len(self.current_input.replace("-", "").replace(".", "")) >= 15:
            return

        self.current_input += number

        self.update_display()

    def clear(self):

        self.current_input = ""
        self.first_number = None
        self.operator = None
        self.reset_display = False

        self.expression_label.config(text="")

        self.update_display()

    def backspace(self):

        if self.reset_display:

            self.current_input = ""
            self.reset_display = False

        else:

            self.current_input = self.current_input[:-1]

        self.update_display()

    def toggle_sign(self):

        if not self.current_input:
            return

        if self.current_input.startswith("-"):
            self.current_input = self.current_input[1:]

        else:
            self.current_input = "-" + self.current_input

        self.update_display()

    # =================================
    # ARITHMETIC
    # =================================

    def operator_click(self, op):

        if not self.current_input:
            return

        try:

            self.first_number = float(self.current_input)

        except ValueError:
            return

        self.operator = op

        self.expression_label.config(
            text=f"{self.current_input} {op}"
        )

        self.current_input = ""
        self.reset_display = False

        self.update_display()

    def calculate(self):

        if self.first_number is None or self.operator is None:
            return

        if not self.current_input:
            return

        try:

            second_number = float(self.current_input)

            result = self.calculator.calculate(
                self.first_number,
                self.operator,
                second_number
            )

            if not (-1e100 < result < 1e100):
                raise OverflowError("Result too large")

            expression = (
                f"{self.format_number(self.first_number)} "
                f"{self.operator} "
                f"{self.format_number(second_number)}"
            )

            result_text = self.format_number(result)

            # Save successful calculation

            self.history.add(expression, result_text)

            self.expression_label.config(
                text=f"{expression} ="
            )

            self.current_input = str(result)

            self.first_number = None
            self.operator = None
            self.reset_display = True

            self.update_display()

        except (ZeroDivisionError, OverflowError, ValueError) as error:

            message = str(error) or "Invalid calculation"

            self.current_input = ""
            self.first_number = None
            self.operator = None
            self.reset_display = True

            self.display.config(text="Math Error")

            self.expression_label.config(
                text=message
            )

    # =================================
    # MEMORY
    # =================================

    def get_current_value(self):

        if not self.current_input:
            return None

        try:
            return float(self.current_input)

        except ValueError:
            return None

    def memory_action(self, action):

        value = self.get_current_value()

        if action == "MC":

            self.memory.clear()

        elif action == "MR":

            recalled = self.memory.recall()

            if recalled is not None:

                self.current_input = str(recalled)
                self.reset_display = False

                self.expression_label.config(
                    text="Memory recalled"
                )

                self.update_display()

        elif value is not None:

            if action == "MS":
                self.memory.store(value)

            elif action == "M+":
                self.memory.add(value)

            elif action == "M-":
                self.memory.subtract(value)

        self.update_memory_indicator()

    # =================================
    # HISTORY WINDOW
    # =================================

    def show_history(self):

        window = tk.Toplevel(self.root)

        window.title("SmartCalc - History Tape")
        window.geometry("380x450")
        window.configure(bg=self.BG)
        window.resizable(False, False)

        tk.Label(
            window,
            text="CALCULATION HISTORY",
            font=("Arial", 16, "bold"),
            bg=self.BG,
            fg=self.TEXT_COLOR
        ).pack(pady=15)

        listbox = tk.Listbox(
            window,
            font=("Arial", 11),
            bg=self.DISPLAY_BG,
            fg=self.TEXT_COLOR,
            selectbackground=self.EQUAL_BG,
            relief="flat"
        )

        listbox.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        for item in self.history.get_all():

            listbox.insert(
                "end",
                f"{item['expression']} = {item['result']}"
            )

        if not self.history.get_all():

            listbox.insert(
                "end",
                "No calculations yet!"
            )

        def clear_history():

            if messagebox.askyesno(
                "Clear History",
                "Are you sure you want to delete all calculations?",
                parent=window
            ):

                self.history.clear()

                listbox.delete(0, "end")
                listbox.insert("end", "No calculations yet!")

        tk.Button(
            window,
            text="Clear History",
            font=("Arial", 12, "bold"),
            bg=self.OPERATOR_BG,
            fg=self.TEXT_COLOR,
            relief="flat",
            command=clear_history
        ).pack(
            fill="x",
            padx=15,
            pady=15
        )

    # =================================
    # BUTTON CONTROLLER
    # =================================

    def button_click(self, value):

        if value.isdigit() or value == ".":

            self.number_click(value)

        elif value in ["+", "-", "×", "÷", "%"]:

            self.operator_click(value)

        elif value == "=":

            self.calculate()

        elif value == "AC":

            self.clear()

        elif value == "⌫":

            self.backspace()

        elif value == "±":

            self.toggle_sign()

        elif value in ["MC", "MR", "MS", "M+", "M-"]:

            self.memory_action(value)

    # =================================
    # KEYBOARD SUPPORT
    # =================================

    def keyboard_input(self, event):

        key = event.keysym
        char = event.char

        if char in "0123456789." and char:

            self.button_click(char)

        elif char in ["+", "-"]:

            self.button_click(char)

        elif char == "*":

            self.button_click("×")

        elif char == "/":

            self.button_click("÷")

        elif char == "%":

            self.button_click("%")

        elif key in ["Return", "KP_Enter"]:

            self.button_click("=")

        elif key == "BackSpace":

            self.button_click("⌫")

        elif key == "Escape":

            self.button_click("AC")

        return "break"
