"""Simple command-line calculator.

Usage:
  python calculator.py

It prompts for two numbers and an operation, then prints the result.
"""


def calculate(a: float, b: float, op: str) -> float:
    """Perform a basic arithmetic operation.

    Supported operations:
      +  addition
      -  subtraction
      *  multiplication
      /  division
      %  modulo
      ^  exponentiation
    """

    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    if op == "%":
        if b == 0:
            raise ZeroDivisionError("Cannot modulo by zero")
        return a % b
    if op == "^":
        return a ** b

    raise ValueError(f"Unsupported operator: {op}")


def _prompt_float(prompt: str) -> float:
    while True:
        val = input(prompt).strip()
        try:
            return float(val)
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    print("Simple Calculator")
    print("Type 'q' at any prompt to exit.")

    while True:
        first = input("Enter first number (or q to quit): ").strip()
        if first.lower() == "q":
            break

        try:
            a = float(first)
        except ValueError:
            print("Please enter a valid number.")
            continue

        op = input("Enter operator (+, -, *, /, %, ^) : ").strip()
        if op.lower() == "q":
            break

        b_input = input("Enter second number (or q to quit): ").strip()
        if b_input.lower() == "q":
            break

        try:
            b = float(b_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        try:
            result = calculate(a, b, op)
        except Exception as e:
            print(f"Error: {e}")
            continue

        print(f"Result: {a} {op} {b} = {result}\n")


if __name__ == "__main__":
    main()
