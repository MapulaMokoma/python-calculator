
"""
Command-Line Calculator with Robust Exception Handling
Author: Mapula Mokoma
"""

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

def modulus(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot perform modulus by zero.")
    return a % b

OPERATIONS = {
    "1": ("Addition (+)", add),
    "2": ("Subtraction (-)", subtract),
    "3": ("Multiplication (*)", multiply),
    "4": ("Division (/)", divide),
    "5": ("Exponentiation (**)", power),
    "6": ("Modulus (%)", modulus),
}

def get_number(prompt: str) -> float:
    text = input(prompt).strip()
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a valid number.")

def main():
    print("=== Python CLI Calculator ===")
    running = True
    while running:
        print("\nSelect an operation:")
        for key, (label, _) in OPERATIONS.items():
            print(f"  {key}. {label}")
        print("  q. Quit")

        choice = input("\nEnter choice: ").strip().lower()
        if choice == "q":
            break

        success = False
        try:
            if choice not in OPERATIONS:
                raise ValueError("Please choose a valid option (1-6 or q).")
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")
            label, func = OPERATIONS[choice]
            result = func(num1, num2)
        except ValueError as err:
            print(f"Input Error: {err}")
        except ZeroDivisionError as err:
            print(f"Math Error: {err}")
        except Exception as err:
            print(f"Unexpected Error: {err}")
        else:
            print(f"\nResult ({label}): {result:.12g}")
            success = True
        finally:
            if success:
                print("Operation successful.")
            else:
                print("Operation failed.")
            again = ""
            while again not in ("y", "yes", "n", "no"):
                again = input("\nPerform another operation? (y/n): ").strip().lower()
            running = again in ("y", "yes")

    print("Exiting calculator. Goodbye!")

if __name__ == "__main__":
    main()
