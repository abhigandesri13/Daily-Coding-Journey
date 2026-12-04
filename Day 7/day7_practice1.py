# Section B – Loops

'''Question 3 – Factorial calculator

Take a number from the user and calculate its factorial using a loop.

Example:
Input: 5
Output: 120


Handle zero and negative numbers correctly.'''

number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not defined for negative numbers.")
elif number == 0:
    print("The factorial of 0 is 1.")
else:
    fact = 1
    i = number
    while i > 0:
        fact *= i
        i -= 1
    print("The factorial of", number, "is:", fact)



#for loop
fact = 1
for i in range(1, number + 1):
    fact *= i
print(fact)



'''Question 4 – Prime number checker

Take a number and determine whether it is prime.

Example:
Input: 7
Output: Prime number

Input: 10
Output: Not a prime number


Remember that numbers less than 2 are not prime.'''

number = int(input("Enter a number: "))

if number < 2:
    print("Not a prime number")
else:
    for i in range(2, number):
        if number % i == 0:
            print("Not a prime number")
            break
    else:
        print("Prime number")   


        