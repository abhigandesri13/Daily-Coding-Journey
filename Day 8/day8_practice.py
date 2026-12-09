# Level 1 – Basic functions

''' 1. Greeting function
Create a function called greet() that prints a welcome message. '''

def greet():
    print("Welcome to the program!")

greet()


'''2. Addition function
Create a function that accepts two numbers and returns their sum.'''

def add_numbers(num1, num2):
    total = num1 + num2
    return total

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print("The sum is:", add_numbers(num1, num2))


'''3. Even or odd
Create a function that accepts an integer and returns whether it is even or odd.'''

def even_or_odd(number):
    if number % 2 == 0:
        return "even"
    else:
        return "odd"

number = int(input("Enter an integer: "))
result = even_or_odd(number)
print("The number is", result)