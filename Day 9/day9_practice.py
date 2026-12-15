# Practical coding examples

''' 1. Function with a default discount '''

def calculate_price(price, discount=10):

    discount_amount = price * discount / 100
    final_price = price - discount_amount
    return final_price

print(calculate_price(1000)) # Uses the default discount of 10%
print(calculate_price(1000, 20)) # Uses a custom discount of 20%


''' 2. Employee salary calculation '''

def calculate_salary(basic_salary, bonus=5000):

    total_salary = basic_salary + bonus
    return total_salary

print(calculate_salary(50000)) # Uses the default bonus of 5000
print(calculate_salary(50000, 10000)) # Uses a custom bonus of 10000


''' 3. Global and local variables '''

company = "Google"  # Global variable

def employee_details():

    employee_name = "Abhi"
    print("Employee Name:", employee_name)  # Local variable
    print("Company:", company)  # Accessing global variable

employee_details()


''' 4. Lambda to find the largest of two numbers '''

largest = lambda a, b: a if a > b else b

print(largest(10, 20))
print(largest(30, 15))


''' 5. Sorting numbers using lambda '''

numbers = [5, 2, 9, 1, 5, 6]
sorted_numbers = sorted(numbers, key=lambda x: x)
print(sorted_numbers)