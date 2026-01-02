# Simple Calculator with a bit of attitude 
# Run this in the terminal and follow the prompts

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        # No math crimes allowed here
        return None
    return a / b


print("Welcome to the Friendly Calculator ")
print("It can add, subtract, multiply, and divide (responsibly).")
print("-" * 45)

while True:
    print("\nChoose an operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "5":
        print("\nCalculator is tired. See you next time ")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Hmm... that option doesn’t exist. Try again.")
        continue

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Those don’t look like numbers. Let’s try that again.")
        continue

    if choice == "1":
        result = add(num1, num2)
        print(f"Result: {num1} + {num2} = {result}")

    elif choice == "2":
        result = subtract(num1, num2)
        print(f"Result: {num1} - {num2} = {result}")

    elif choice == "3":
        result = multiply(num1, num2)
        print(f"Result: {num1} * {num2} = {result}")

    elif choice == "4":
        result = divide(num1, num2)
        if result is None:
            print("Oops! You tried to divide by zero ")
            print("Even calculators have limits. Try another number.")
        else:
            print(f"Result: {num1} / {num2} = {result}")
