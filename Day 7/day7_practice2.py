#Section C – Strings and lists

'''Question 5 – String analyser

Take a sentence from the user and display:
1. Total characters.
2. Total words.
3. Total vowels.
4. Reversed sentence.
Use string methods and loops.'''

sentence = input("Enter a sentence: ")

# 1
print("Total characters:", len(sentence))

# 2
words = sentence.split()
print("Words:", words)
print("Total words:", len(words))

# 3
vowels = "aeiouAEIOU"
vowel_count = 0
for char in sentence:
    if char in vowels:
        vowel_count += 1
print("Total vowels:", vowel_count)

# 4
print("Reversed sentence:", sentence[::-1])  # for sentence
print("Reversed words:", words[::-1])        # for words

# using a loop to reverse the words in the sentence
reversed_words = ""
for char in sentence:
    reversed_words = char + reversed_words
print("Reversed sentence using loop:", reversed_words)


''' Question 6 – List analyser

Create a list of numbers and calculate:
1. Sum of all elements.
2. Average.
3. Largest element.
4. Smallest element.
5. Number of even elements.
Use loops and built-in functions where appropriate. '''

numbers = [13, 30, 6, 20, 8, 26, 56]

# 1
total = sum(numbers)
print("Sum of all elements:", total)

# loop
total = 0
for num in numbers:
    total += num
print("Sum of all elements using loop:", total)

# 2
average = total / len(numbers)
print("Average:", average)

#3
print("Largest_number:", max(numbers))

#4
print("Smallest_number:", min(numbers))

# using loop
largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print("Largest Number:", largest)
print("Smallest Number:", smallest)

# 5
even_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
print("Number of even elements:", even_count)

