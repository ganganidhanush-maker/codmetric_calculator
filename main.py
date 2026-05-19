print("CALCULATOR")


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def multiply(a, b):
    return a * b


def div(a, b):
    return a / b


while True:
    try:
        print("Select operation")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 5:
            print("Exiting the calculator. Goodbye!")
            break
        elif choice not in [1, 2, 3, 4]:
            print("Invalid choice")
            continue

        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))

        if choice == 1:
            print(f"Result: {add(a, b)}")
        elif choice == 2:
            print(f"Result: {sub(a, b)}")
        elif choice == 3:
            print(f"Result: {multiply(a, b)}")
        elif choice == 4:
            print(f"Result: {div(a, b)}")
        

    except ValueError:
        print("Invalid input. Please enter a number.")
    except ZeroDivisionError:
        print(
            "Cannot divide by zero. Please enter a non-zero number for the second operand."
        )
    except KeyboardInterrupt:
        print("\nExiting the calculator. Goodbye!")
        break
