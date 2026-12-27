''' Question 1 – Number analyser

Create a function that accepts an integer and returns:
- Whether it is positive, negative or zero.
- Whether it is even or odd.
- Its square.
- Its factorial, when the number is non-negative.
Example:
Input: 5

Sign: Positive
Parity: Odd
Square: 25
Factorial: 120

Handle zero and negative numbers correctly.'''

def number_sign(number):
    if number > 0:
        return "Positive"
    elif number == 0:
        return "Zero"
    else:
        return "Negative"


def number_parity(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


def square_number(number):
    square = number ** 2
    return square


def factorial_number(number):
    if number < 0:
        return "Not defined for negative integers"

    total = 1
    for num in range(1, number + 1):
        total = total * num

    return total


def number_analyser(number):
    sign = number_sign(number)
    parity = number_parity(number)
    square = square_number(number)
    factorial = factorial_number(number)

    return sign, parity, square, factorial


# Taking input from user
try:
    number = int(input("Enter a number: "))

    # Function calling and tuple unpacking
    sign, parity, square, factorial = number_analyser(number)

    # Display results
    print("Sign:", sign)
    print("Parity:", parity)
    print("Square:", square)
    print("Factorial:", factorial)

except ValueError:
    print("Invalid input! Please enter a valid integer.")



''' Question 2 – List analyser

Create a function that accepts a list of numbers and returns:
- Sum.
- Average.
- Largest number.
- Smallest number.
- Even count.
- Odd count.
Handle an empty list.

Example:
numbers = [10, 15, 20, 25, 30]

Expected results:
Sum: 100
Average: 20.0
Largest: 30
Smallest: 10
Even count: 3
Odd count: 2 '''

def sum_number(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

def average_number(numbers):
    total = sum_number(numbers)
    average = total / len(numbers)
    return average

def largest_number(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

def smallest_number(numbers):
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest

def even_number(numbers):
    count = 0
    for num in numbers:
        if num % 2 == 0:
            count += 1
    return count

def odd_number(numbers):
    count = 0
    for num in numbers:
        if num % 2 != 0:
            count += 1
    return count

def list_analyser(numbers):
    if len(numbers) == 0:
        return None

    total = sum_number(numbers)
    average = average_number(numbers)
    largest = largest_number(numbers)
    smallest = smallest_number(numbers)
    even = even_number(numbers)
    odd = odd_number(numbers)

    return total, average, largest, smallest, even, odd

# Taking input from user
try:
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    '''# using a loop to take multiple numbers from the user

    numbers = []

    n = int(input("How many numbers do you want to enter? "))

    for i in range(n):
       num = int(input(f"Enter number {i + 1}: "))
       numbers.append(num)

    print("Numbers:", numbers)'''


    if len(numbers) == 0:
        print("The list is empty.")
    else:
        total, average, largest, smallest, even, odd = list_analyser(numbers)

        # Display results
        print("Sum:", total)
        print("Average:", average)
        print("Largest:", largest)
        print("Smallest:", smallest)
        print("Even count:", even)
        print("Odd count:", odd)

except ValueError:
    print("Invalid input! Please enter valid integers separated by spaces.")



''' Question 3 – String analyser

Create separate functions to:
1. Count vowels.
2. Count words.
3. Reverse a string.
4. Check whether the string is a palindrome.

Example:
Input: madam

Vowels: 2
Words: 1
Reversed: madam
Palindrome: True '''

def count_vowels(sentence):
    vowels = "aeiouAEIOU"
    count = 0

    for ch in sentence:
        if ch in vowels:
            count += 1

    return count

def count_words(sentence):
    words = sentence.split()
    return len(words)

def reverse_string(sentence):
    reversed_text = sentence[::-1]
    return reversed_text

def check_palindrome(sentence):
    cleaned_text = sentence.lower()
    reversed_text = cleaned_text[::-1]

    if cleaned_text == reversed_text:
        return True
    else:
        return False


def string_analyser(sentence):
    vowels = count_vowels(sentence)
    words = count_words(sentence)
    reversed_text = reverse_string(sentence)
    palindrome = check_palindrome(sentence)

    return vowels, words, reversed_text, palindrome

sentence = input("Enter a sentence: ")

# Function calling and tuple unpacking
vowels, words, reversed_text, palindrome = string_analyser(sentence)

print("Vowels:", vowels)
print("Words:", words)
print("Reversed:", reversed_text)
print("Palindrome:", palindrome)

    

''' Question 4 – Dictionary frequency counter

Given a list:
numbers = [1, 2, 3, 1, 2, 1, 4, 3, 2]

Count the frequency of every element using a dictionary.

Expected output:
1 : 3
2 : 3
3 : 2
4 : 1

Also identify the number with the highest frequency. '''

def frequency_check(numbers):
    frequency = {}

    for number in numbers:
        if number in frequency:
            frequency[number] += 1
        else:
            frequency[number] = 1

    return frequency

numbers = [1, 2, 3, 1, 2, 1, 4, 3, 2]

frequency = frequency_check(numbers)

for number, count in frequency.items():
    print(number, ":", count)

highest_count = 0
for number, count in frequency.items():
    if count > highest_count:
        highest_count = count

highest_numbers = []
for number, count in frequency.items():
    if count == highest_count:
        highest_numbers.append(number)
    
print("Highest frequency:", highest_count)
print("Numbers with highest frequency:", highest_numbers)



''' Question 5 – Employee salary calculator

Create a function with:
- Basic salary.
- Default bonus of ₹5,000.
- Default deductions of ₹2,000.
Calculate and return the final salary.

Use both positional and keyword arguments to test your function.'''

def salary_calculation(basic_salary, bonus=5000, deductions=2000):           # Default arguments
    final_salary = basic_salary + bonus - deductions
    return final_salary


# Taking input from user
try:
    basic_salary = int(input("Enter basic salary: "))

    print("\nDefault Bonus: Rs. 5000")
    print("Default Deductions: Rs. 2000")

    bonus_input = input("\nEnter bonus (or press Enter for default): ")
    deductions_input = input("Enter deductions (or press Enter for default): ")

    if bonus_input.strip() == "":
        bonus = 5000
    else:
        bonus = int(bonus_input)

    if deductions_input.strip() == "":
        deductions = 2000
    else:
        deductions = int(deductions_input)

    if basic_salary < 0 or bonus < 0 or deductions < 0:
        print("Invalid input! Salary, bonus, and deductions cannot be negative.")

    else:
        # Using positional arguments
        positional_salary = salary_calculation(basic_salary, bonus, deductions)

        # Using keyword arguments
        keyword_salary = salary_calculation(basic_salary=basic_salary, deductions=deductions, bonus=bonus)

        # Display results
        print("\nEmployee Salary Details")
        print("Basic Salary: Rs.", basic_salary)
        print("Bonus: Rs.", bonus)
        print("Deductions: Rs.", deductions)

        print("\nUsing Positional Arguments:")
        print("Final Salary: Rs.", positional_salary)

        print("\nUsing Keyword Arguments:")
        print("Final Salary: Rs.", keyword_salary)
        
        print(salary_calculation(basic_salary))

except ValueError:
    print("Invalid input! Please enter valid whole numbers.")