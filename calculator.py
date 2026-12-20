def add(number1, number2):
    return number1 + number2


def subtract(number1, number2):
    return number1 - number2


def multiply(number1, number2):
    return number1 * number2


def divide(number1, number2):
    if number2 == 0:
        return "Error: Zero se divide nahi kar sakte"
    return number1 / number2


print("Basic Calculator")
print("Operations: +, -, *, /")

while True:
    try:
        number1 = float(input("Pehla number: "))
        operator = input("Operation (+, -, *, /): ").strip()
        number2 = float(input("Doosra number: "))

        if operator == "+":
            result = add(number1, number2)
        elif operator == "-":
            result = subtract(number1, number2)
        elif operator == "*":
            result = multiply(number1, number2)
        elif operator == "/":
            result = divide(number1, number2)
        else:
            print("Galat operation!")
            continue

        print("Result:", result)

    except ValueError:
        print("Galat number! Kripya number likhein.")

    choice = input("Dobara calculate karna hai? (y/n): ").strip().lower()
    if choice != "y":
        break
