# Name: VILA, KEVIN V.
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit
# Date: December 2026


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def build_fibonacci_terms(count, first=0, second=1):
    if count == 0:
        return []
    return [first] + build_fibonacci_terms(count - 1, second, first + second)


def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Search in a List")
        print("5. Exit")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                number = int(input("Enter a non-negative number: "))
                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))

            elif choice == "2":
                number = int(input("Enter the number of terms: "))
                if number < 0:
                    print("Please enter a non-negative number.")
                elif number == 0:
                    print("Fibonacci Sequence: []")
                else:
                    print("Fibonacci Sequence:", build_fibonacci_terms(number))
                    print("Nth Fibonacci Number:", fibonacci(number - 1))

            elif choice == "3":
                number = int(input("Enter a non-negative number: "))
                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(number))

            elif choice == "4":
                values = input("Enter list values separated by commas: ")
                items = [item.strip() for item in values.split(",")]
                target = input("Enter the value to search: ").strip()
                print("Found:", search(items, target))

            elif choice == "5":
                print("Thank you for using Recursion Toolkit!")
                break
            else:
                print("Invalid choice. Select 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


if __name__ == "__main__":
    main()
