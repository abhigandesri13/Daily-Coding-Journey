# Level 3 – Practical mini project

''' 8. Calculator using functions

Build a calculator using separate functions:
- add(a, b)
- subtract(a, b)
- multiply(a, b)
- divide(a, b)
Requirements:
1. Take two numbers from the user.
2. Display the available operations.
3. Call the appropriate function based on the user's choice.
4. Display the returned result.
5. Handle division by zero and invalid choices.
This mini project should demonstrate that you can divide a program into smaller reusable functions. '''

def add_numbers(a, b):
    return a+b
def sub_numbers(a, b):
    return a-b
def multiply_numbers(a, b):
    return a*b
def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a/b

while True:
    try:
        print("Select operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        choice = int(input("Enter choice an operation number: "))

        if choice == 5:
            print("Exiting the calculator")
            break
        if choice < 1 or choice > 5:
            print("\nInvalid choice. Please select a valid operation.\n")
            continue
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice == 1:
            print("\nAddition result:", add_numbers(num1, num2),"\n")
        elif choice == 2:
            print("\nSubtraction result:", sub_numbers(num1, num2),"\n")
        elif choice == 3:
            print("\nMultiplication result:", multiply_numbers(num1, num2),"\n")
        elif choice == 4:
            print("\nDivision result:", divide_numbers(num1, num2),"\n")
    except ValueError:
        print("\nInvalid input. Enter Numeric valid input.\n")
    
