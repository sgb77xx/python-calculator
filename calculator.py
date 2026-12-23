def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

print("Simple Calculator")
print("Type expressions like: 5 + 3")
print("Type 'exit' to quit\n")

while True:
    expression = input("Enter expression: ").strip()

    if expression.lower() == "exit":
        print("Goodbye!")
        break

    parts = expression.split()

    if len(parts) != 3:
        print("Please use the format: number operator number (example: 10 + 5)")
        continue

    try:
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])

        if operator == "+":
            result = add(num1, num2)
        elif operator == "-":
            result = subtract(num1, num2)
        elif operator == "*":
            result = multiply(num1, num2)
        elif operator == "/":
            result = divide(num1, num2)
        else:
            print("Only +, -, *, / are supported")
            continue

        print("Result:", result)
        print()

    except ValueError:
        print("Please enter valid numbers.\n")