
print("Better Calculator (type q to quit)")
history = []  # stores past calculations


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("❌ Please enter a valid number (example: 10 or 3.5).")


def calculate(op, a, b):
    """Return (result, error_message). error_message is None if OK."""
    if op == "+":
        return a + b, None
    if op == "-":
        return a - b, None
    if op == "*":
        return a * b, None
    if op == "/":
        if b == 0:
            return None, "❌ Cannot divide by zero."
        return a / b, None
    if op == "**":  # power
        return a ** b, None
    if op == "%":   # percent: a % of b (example: 20 % of 50 = 10)
        return (a / 100) * b, None

    return None, "❌ Unknown operation."


while True:
    op = input("Operation (+, -, *, /, **, %, h=history, c=clear, q=quit): ").strip().lower()

    if op == "q":
        print("Bye!")
        break

    if op == "h":
        if not history:
            print("No history yet.")
        else:
            print("---- History ----")
            for item in history[-10:]:  # show last 10
                print(item)
            print("-----------------")
        continue

    if op == "c":
        history.clear()
        print("History cleared.")
        continue

    # Accept only these operations
    valid_ops = {"+", "-", "*", "/", "**", "%"}
    if op not in valid_ops:
        print("❌ Invalid operation. Try again.")
        continue

    a = get_number("First number: ")
    b = get_number("Second number: ")

    result, err = calculate(op, a, b)

    if err:
        print(err)
    else:
        # round for nice display, but keep real value
        display = round(result, 6)
        line = f"{a} {op} {b} = {display}"
        print("Result:", display)
        history.append(line)

    print()  # blank line
