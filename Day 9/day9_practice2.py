# Beginner/intermediate exercises

''' 5. Default discount calculator
Create a function that accepts a product price and discount percentage. Set the default discount to 10%. '''

def calculate_price(price, discount=10):

    discount_amount = price * discount / 100
    final_price = price - discount_amount
    print("Final Price after discount:", final_price)

calculate_price(1000)  # Uses the default discount of 10%
calculate_price(1000, 20)  # Uses a custom discount of 20%


''' 6. Positional and keyword arguments
Create a function to calculate an employee's salary using basic salary, bonus and deductions. Provide default values for bonus and deductions. Test it with positional and keyword arguments.  '''

def calculate_salary(salary, bonus=5000, deductions=2000):
    total_salary = salary + bonus - deductions
    print("Total Salary:", total_salary)

calculate_salary(50000)  # Uses default bonus and deductions
calculate_salary(50000, 10000, 3000)  # Positional arguments
calculate_salary(50000, deductions=1000, bonus=4000)  # Keyword arguments   


''' 7. Lambda functions
Write lambda functions to:
- Calculate the square of a number.
- Add two numbers.
- Find the largest of two numbers.
- Check whether a number is even or odd. '''

square = lambda x: x ** 2

add = lambda a, b: a + b

largest = lambda a, b: a if a > b else b

is_even = lambda x: "Even" if x % 2 == 0 else "Odd"

print("Square of 5:", square(5))
print("Sum of 10 and 20:", add(10, 20)) 
print("Largest of 15 and 25:", largest(15, 25))
print("Check if 10 is even or odd:", is_even(10))