# =========================================================
# calculator_engine.py
# =========================================================

import math
import re


class CalculatorEngine:

    def __init__(self):

        self.expression = ""

        self.max_display_length = 13

        self.operator_symbols = ["+", "-", "×", "÷"]

        self.function_buttons = [
            "sin",
            "cos",
            "tan",
            "log",
            "ln",
            "²√x"
        ]

    # =====================================================
    # DISPLAY VALUE
    # =====================================================

    def get_display(self):

        if self.expression == "":
            return "0"

        return self.expression[-self.max_display_length:]

    # =====================================================
    # CLEAR
    # =====================================================

    def clear(self):

        self.expression = ""

        return self.get_display()

    # =====================================================
    # BACKSPACE
    # =====================================================

    def backspace(self):

        self.expression = self.expression[:-1]

        return self.get_display()

    # =====================================================
    # PLUS MINUS
    # =====================================================

    def plus_minus(self):

        if self.expression.startswith("-"):
            self.expression = self.expression[1:]
        else:
            self.expression = "-" + self.expression

        return self.get_display()

    # =====================================================
    # SMART APPEND
    # =====================================================

    def append(self, value):

        # =================================================
        # PREVENT MULTIPLE DECIMALS
        # =================================================

        if value == ".":

            current_number = re.split(r'[+\-×÷()]', self.expression)[-1]

            if "." in current_number:
                return self.get_display()

            if current_number == "":
                self.expression += "0"

        # =================================================
        # PREVENT DOUBLE OPERATORS
        # =================================================

        if value in self.operator_symbols:

            if self.expression == "":
                return self.get_display()

            if self.expression[-1] in self.operator_symbols:
                self.expression = self.expression[:-1]

        # =================================================
        # IMPLICIT MULTIPLICATION
        # =================================================

        if self.expression != "":

            last = self.expression[-1]

            implicit_targets = [
                "(",
                "π",
                "e",
                "sin",
                "cos",
                "tan",
                "log",
                "ln",
                "²√x"
            ]

            if (
                (last.isdigit() or last == ")")
                and value in implicit_targets
            ):
                self.expression += "×"

        # =================================================
        # APPEND VALUE
        # =================================================

        self.expression += value

        return self.get_display()

    # =====================================================
    # TRANSLATE TO PYTHON
    # =====================================================

    def translate_expression(self):

        expr = self.expression

        expr = expr.replace("×", "*")
        expr = expr.replace("÷", "/")

        expr = expr.replace("π", "math.pi")

        expr = re.sub(r'(?<!math\.)\be\b', 'math.e', expr)

        expr = expr.replace("x²", "**2")
        expr = expr.replace("xʸ", "**")

        expr = expr.replace("10ˣ", "10**")
        expr = expr.replace("eˣ", "math.e**")

        expr = expr.replace("sin", "math.sin")
        expr = expr.replace("cos", "math.cos")
        expr = expr.replace("tan", "math.tan")

        expr = expr.replace("log", "math.log10")
        expr = expr.replace("ln", "math.log")

        expr = expr.replace("²√x", "math.sqrt")

        expr = expr.replace("1/x", "1/")

        expr = expr.replace("%", "/100")

        return expr

    # =====================================================
    # EVALUATE
    # =====================================================

    def evaluate(self):

        try:

            expr = self.translate_expression()

            open_count = expr.count("(")
            close_count = expr.count(")")

            if open_count > close_count:
                expr += ")" * (open_count - close_count)

            result = eval(
                expr,
                {
                    "__builtins__": None
                },
                {
                    "math": math
                }
            )

            if isinstance(result, float):

                result = round(result, 10)

                if result.is_integer():
                    result = int(result)

            self.expression = str(result)

            return self.get_display()

        except:

            self.expression = ""
            return "Error"