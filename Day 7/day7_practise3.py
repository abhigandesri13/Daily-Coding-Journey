# Section D – Tuples, sets and dictionaries

''' Question 7 – Unique numbers and common elements

Given two lists:

list1 = [10, 20, 30, 20, 40, 50]
list2 = [30, 40, 50, 60, 70]

Your program should:
1. Remove duplicates from both lists using sets.
2. Display the unique elements.
3. Find their common elements.
4. Find the elements present only in the first set. '''

list1 = [10, 20, 30, 20, 40, 50]
list2 = [30, 40, 50, 60, 70]

# 1
set1 = set(list1)
set2 = set(list2)

# 2
print("Unique elements in list1:", set1)
print("Unique elements in list2:", set2)

# 3
print("Common elements:", set1 & set2)

# 4
print("Elements only in the first set:", set1 - set2)


'''Question 8 – Character frequency (8 marks)

Take a string from the user and count how many times each character appears using a dictionary.

Example:
Input: banana

Output:
b : 1
a : 3
n : 2

Try to preserve the order in which characters first appear.'''

word = input("Enter a string: ")

frequency = {}

for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character frequency:")

for char, count in frequency.items():
    print(f"{char} : {count}")