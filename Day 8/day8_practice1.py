# Level 2 – Beginner/intermediate

''' 4. Largest of three numbers
Create a function that accepts three numbers and returns the largest number. Handle equal values correctly. '''

def largest_of_three(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))  
num3 = int(input("Enter the third number: "))
largest = largest_of_three(num1, num2, num3)
print("The largest number is:", largest)


'''5. Factorial function
Create a function that accepts an integer and returns its factorial. Handle negative numbers and zero.'''

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

number = int(input("Enter an integer: "))
fact = factorial(number)    
print(f"The factorial of {number} is: {fact}")


''' 6. String analyser

Create separate functions to:
- Count the vowels in a string.
- Count the words in a sentence.
- Reverse a string. '''

def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

def count_words(sentence):
    words = sentence.split()
    return len(words)   

def reverse_string(s):
    reversed_text = ""
    for char in s:
        reversed_text = char + reversed_text
    return reversed_text

text = input("Enter a string: ")

count_v = count_vowels(text)
count_w = count_words(text) 
reversed_textt = reverse_string(text)

print("Number of vowels:", count_v)
print("Number of words:", count_w)
print("Reversed string:", reversed_textt)



''' 7. List analyser
Create a function that accepts a list and returns its sum, average, largest and smallest values. Handle an empty list. '''

def list_analyser(lst):
    if len(lst) == 0:
        return "List is Empty"

    total = 0
    for num in lst:
        total += num
    average = total / len(lst)

    largest = lst[0]
    for num in lst: 
        if largest < num:
            largest = num

    smallest = lst[0]
    for num in lst:
        if smallest > num:
            smallest = num

    return total, average, largest, smallest 

numbers = []
count = int(input("How many numbers? "))
for i in range(count):
    num = int(input("Enter number: "))
    numbers.append(num)
result = list_analyser(numbers)

if result == "List is Empty":
    print(result)   
else:
    total, average, largest, smallest = result
    print("Sum:", total)
    print("Average:", average)
    print("Largest:", largest)
    print("Smallest:", smallest)

# built-in functions
def list_analyser(lst):

    if len(lst) == 0:
        return "List is empty"

    total = sum(lst)
    average = total / len(lst)
    largest = max(lst)
    smallest = min(lst)

    return total, average, largest, smallest


numbers = []

count = int(input("How many numbers? "))

for i in range(count):
    num = int(input("Enter number: "))
    numbers.append(num)

result = list_analyser(numbers)

if result == "List is empty":
    print(result)
else:
    total, average, largest, smallest = result

    print("Sum:", total)
    print("Average:", average)
    print("Largest:", largest)
    print("Smallest:", smallest)