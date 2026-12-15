# Basic exercises
''' 1. Local and global variables
Create a global variable company. Create a function that declares a local variable employee and prints both. '''

company = "Microsoft"  # Global variable

def employee_info():

    name = "Abhi"  # Local variable
    print("Employee Name:", name)  
    print("Company:", company)

employee_info()


''' 2. Global keyword
Create a global variable count = 10. Write a function that increases it by 5 using the global keyword. '''

count = 10 

def increase_count():
    global count  
    count += 5
    print("Updated Count:", count)

increase_count()  


''' 3. Default arguments
Create a function greet() that accepts a name and a greeting message with a default value of "Hello".

Example:   greet("Abhi")
           greet("Rahul", "Good morning") '''

def greet(name, message="Hello"):
    print(message, name)

greet("Abhi")  # Uses the default greeting message
greet("Avika", "Good morning")  # Uses a custom greeting message


''' 4. Keyword arguments
Create a function that accepts a student's name, age and branch. Call it using keyword arguments in a different order. '''

def student_info(name, age, branch):
    print("Name:", name)
    print("Age:", age)
    print("Branch:", branch)

student_info(age=20, branch="CSE", name="Abhi") 

