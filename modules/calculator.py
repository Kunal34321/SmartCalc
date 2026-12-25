
class Calculator:

    @staticmethod
    def calculate(first, operator, second):

        if operator == "+":
            return first + second

        elif operator == "-":
            return first - second

        elif operator == "×":
            return first * second

        elif operator == "÷":

            if second == 0:
                raise ZeroDivisionError("Cannot divide by zero")

            return first / second

        elif operator == "%":

            if second == 0:
                raise ZeroDivisionError("Cannot calculate modulus by zero")

            return first % second

        else:
            raise ValueError("Unknown operator")
