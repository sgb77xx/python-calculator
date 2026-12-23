import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def calculator():
    print("=" * 40)
    print("       Improved Python Calculator")
    print("=" * 40)
    print("Supported operators: +  -  *  /  %  **  //")
    print("Type 'help' for instructions")
    print("Type 'exit' to quit\n")

    history = []
    previous = 0

    while True:
        try:
            expression = input(">>> ").strip()

            if not expression:
                continue

            if expression.lower() == "exit":
                print("\nGoodbye!")
                break

            if expression.lower() == "help":
                print("""
Instructions:
  - Normal:  12 + 5
  - Use previous answer:  * 3     or     ans * 3
  - Power:  2 ** 8
  - Remainder:  17 % 5
  - Commands: help, history, clear, exit
                """)
                continue

            if expression.lower() == "clear":
                clear_screen()
                continue

            if expression.lower() == "history":
                if not history:
                    print("No history yet.")
                else:
                    print("\n--- History ---")
                    for item in history[-10:]:
                        print(item)
                    print("---------------\n")
                continue

            # Replace "ans" with previous result
            expression = expression.replace("ans", str(previous))

            parts = expression.split()

            # Allow short form like "+ 5" (uses previous result)
            if len(parts) == 2 and parts[0] in ["+", "-", "*", "/", "%", "**", "//"]:
                num1 = previous
                operator = parts[0]
                num2 = float(parts[1])
            elif len(parts) == 3:
                num1 = float(parts[0])
                operator = parts[1]
                num2 = float(parts[2])
            else:
                print("Invalid format. Examples: 10 + 5   or   * 3")
                continue

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero")
                    continue
                result = num1 / num2
            elif operator == "%":
                result = num1 % num2
            elif operator == "**":
                result = num1 ** num2
            elif operator == "//":
                if num2 == 0:
                    print("Error: Cannot divide by zero")
                    continue
                result = num1 // num2
            else:
                print("Unsupported operator. Use + - * / % ** //")
                continue

            # Save result
            previous = result
            entry = f"{num1} {operator} {num2} = {result}"
            history.append(entry)

            print(f"Result: {result}\n")

        except ValueError:
            print("Please enter valid numbers.\n")
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    calculator()