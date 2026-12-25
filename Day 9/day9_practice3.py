# Practical mini project

''' 8. Employee Salary Management System

Build a small salary calculator using functions.

Requirements:
- Accept employee name and basic salary.
- Use default bonus of ₹5,000.
- Use default deductions of ₹2,000.
- Allow bonus and deductions to be overridden.
- Calculate and return the final salary.
- Display employee details.
Use separate functions where appropriate, and use positional and keyword arguments in your calls. '''

def calculate_salary(basic_salary, bonus=5000, deductions=2000): # Default arguments

    final_salary = basic_salary + bonus - deductions
    return final_salary

def display_employee_details(employee_name, basic_salary, bonus=5000, deductions=2000):

    final_salary = calculate_salary(basic_salary, bonus, deductions)
    print("Employee Name: ", employee_name)
    print("Basic Salary: ", basic_salary)
    print("Bonus: ", bonus)
    print("Deductions: ", deductions)
    print("Final Salary: ", final_salary)


employee_name = input("Enter employee name: ").strip()
try:
    basic_salary = float(input("Enter basic salary: "))
except ValueError:
    print("Invalid input for basic salary. Please enter a valid number.")
    exit()

bonus = input("Enter bonus (press Enter to use default): ")
if bonus == "":
    bonus = 5000
else:
    bonus = float(bonus)

deductions = input("Enter deductions (press Enter to use default): ")
if deductions == "":
    deductions = 2000
else:
    deductions = float(deductions)

display_employee_details(employee_name, basic_salary, bonus, deductions)  # Using positional arguments
display_employee_details(employee_name, basic_salary)  # Using default bonus and deductions
display_employee_details(employee_name, basic_salary, deductions=deductions, bonus=bonus)  # Using keyword arguments  

    





# complete correct version 

# Taking employee details
employee_name = input("Enter employee name: ").strip()

try:
    basic_salary = float(input("Enter basic salary: "))
    bonus_input = input("Enter bonus (press Enter for default): ")
    bonus = 5000 if bonus_input == "" else float(bonus_input)

    deductions_input = input("Enter deductions (press Enter for default): ")
    deductions = 2000 if deductions_input == "" else float(deductions_input)

    # Validate numeric values
    if basic_salary < 0 or bonus < 0 or deductions < 0:
        print("Error: Salary, bonus and deductions must be non-negative.")

    else:
        # Using keyword arguments
        display_employee_details(
            employee_name,
            basic_salary,
            bonus=bonus,
            deductions=deductions
        )

except ValueError:
    print("Error: Please enter valid numeric values.")
