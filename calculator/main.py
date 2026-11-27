
from art import logo


def add(n1, n2):
  return n1 + n2


def subtract(n1, n2):
  return n1 - n2


def multiply(n1, n2):
  return n1 * n2


def divide(n1, n2):
  return n1 / n2


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculator():
  print(logo)
  should_accumulate = True
  n1 = float(input("Enter the first number: "))

  while should_accumulate:
    for symbol in operations:
      print(symbol)
    operation_symbol = input("Pick the operation you wish to use: ")
    n2 = float(input("Enter the second number: "))

    answer = operations[operation_symbol](n1, n2)
    print(f"The answer is: {answer}")

    choice = input(
        f"Type 'y' to continue calculating with {answer}, or type 'n' to start"
        " a new calculation: "
    )

    if choice == "y":
      n1 = answer
    else:
      should_accumulate = False
      print("\n" * 20)
      calculator()


calculator()


