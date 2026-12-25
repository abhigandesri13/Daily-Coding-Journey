# Debugging assessment 

''' Q1. Identify and fix the error            # Syntax Error

def add(a, b)
    return a + b
print(add(10, 20)) '''

def add(a, b):  # Mistake: Missing colon after parameters
    return a + b
print(add(10, 20))



''' Q2. Identify and fix the error               # Index Error

numbers = [10, 20, 30]
for i in range(1, len(numbers)):
    print(numbers[i + 1]) '''

numbers = [10, 20, 30]

for i in range(len(numbers)):  # Mistake: Incorrect starting index
    print(numbers[i])  # Mistake: Index exceeds list length



''' Q3. Identify and fix the logic error                  # Logic Error

def calculate_total(numbers):
    total = 0

    for num in numbers:
        total += num
        return total

print(calculate_total([10, 20, 30]))

The function should return the sum of every element. '''

def calculate_total(numbers):
    total = 0

    for num in numbers:
        total += num

    return total  # Mistake: Return was inside loop

print(calculate_total([10, 20, 30]))




''' Q4. Identify and fix the error                # Default Argument Error

def greet(name="Guest", age):
    print(name, age)

greet("Abhi", 21) '''

def greet(age, name="Guest"):  # Mistake: Default parameter before required
    print(name, age)

greet(21, "Abhi")  # Corrected positional argument order