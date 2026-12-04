# Section A – Basics and conditions

'''Question 1 – Basic calculator

Write a program that:
1. Takes two numbers from the user.
2. Calculates their addition, subtraction, multiplication and division.
3. Displays all four results.
4. Handles division by zero.'''

#1
number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

print("Number 1: ", number1)
print("Number 2: ", number2)

#2
addition = number1 + number2
subtraction = number1 - number2
multiplication = number1 * number2

#3
print("Addition: ", addition)
print("Subtraction: ", subtraction)
print("Multiplication: ", multiplication)

#4 
if number2 == 0:
    print("Division: Cannot divide by zero")
else:
    division = number1 / number2
    print("Division: ", division)



'''Question 2 – Number classification

Take an integer from the user and identify:
- Whether it is positive, negative or zero.
- Whether it is even or odd.
Use conditional statements.'''

number = int(input("Enter an integer: "))

if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

