# Built-in Functions Practice
"""
1. Find Largest Number (using Max())
2. Check Palindrome (using reversed() & join())
3. Count Even Numbers (using filter())
4. Count odd numbers (using filter())
5. Remove Duplicates (using set())
6. Sum of Digits (using sum())
7. Sort Words Alphabetically (using sorted())
8. Index with value (using enumerate())
9. List comprehension with zip()
"""

# Find Largest Number (using Max())
"""
input : [12,78,32,54,69,100]
output : 100

numbers = [12,78,32,54,69,100]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print(largest)
print(max(numbers))
print(min(numbers))
"""

#Check Palindrome (using reversed() & join())
"""
word = input("Enter a word: ")
cleaned_word = ''.join(c.lower() for c in word if c.isalnum())
if cleaned_word == cleaned_word[::-1]:
    print(f"'{word}' is a palindrome.")
else:
    print(f"'{word}' is not a palindrome.")

s = input()
print("palindrome" if s==s [::-1] else "not palindrome")
print("".join(reversed(s)))
print(list(reversed([1,2,3,4,5])))
"""

# Count Even Numbers (using filter())
"""
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)
"""

# Count odd numbers (using filter())    
"""
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)
"""

# Remove Duplicates (using set())
"""
numbers = [1, 2, 3, 4, 5, 2, 3, 1]
print(set(numbers))
"""

#Sum of Digits (using sum())
"""
input : 123
output : 6

num = input()
digit_sum = sum(int(digit) for digit in num)
print(digit_sum)

num = input()
res = [int (ch) for ch in str(num)]
print(sum(res))
"""

# Sort words alphabetically (using sorted())
"""
words = ["banana", "apple", "cherry", "date"]
print(sorted(words))
"""

#Index with value (using enumerate())
"""
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"Index: {index}, Fruit: {fruit}")
"""

# List comprehension with zip()
"""
input : [1, 2, 3, 4, 5]
        [10, 20, 30, 40, 50]
output : [11, 22, 33, 44, 55]

num1 = [1, 2, 3, 4, 5]
num2 = [10, 20, 30, 40, 50] 
result = [a + b for a, b in zip(num, num2)]
print(result)
"""

