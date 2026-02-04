def calculator():
    while True:
        print("\n" + "=" * 40)
        print("MENU CALCULATOR")
        print("=" * 40)
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("👋 Exiting Calculator...")
            break

        num1 = float(input("Enter first number  : "))
        num2 = float(input("Enter second number : "))

        print("-" * 40)

        if choice == "1":
            result = num1 + num2
            print("Addition =", result)

        elif choice == "2":
            result = num1 - num2
            print("Subtraction =", result)

        elif choice == "3":
            result = num1 * num2
            print("Multiplication =", result)

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
            else:
                result = num1 / num2
                print("Division =", result)

        else:
            print("Invalid choice!")

        print("-" * 40)

if __name__ == "__main__":
    calculator()
