# Built in Functions Practice
"""
1. Find Largest Number (using Max())
2. Find Smallest Number (using Min())
3. Sum of Numbers (using sum())
4. Absolute Value (using abs())
5. Factorial (using math.factorial())
6. Square Root (using math.sqrt())
"""

"""
print(min([1,2,3,4]))
print(max([1,2,3,4]))
print(sum([1,2,3,4]))
print(abs(12))
print(abs(-10))

import math
print(dir(math))
print(math.factorial(5))
print(math.sqrt(16))
"""

# GDC of two numbers 
"""
input : 8 ,10
output : 2

### Example 1 ###

def gcd(n):
    factors = []
    for i in range(1, n + 1):   
        if n % i == 0:
            factors.append(i)
    return factors
print(gcd(8))
print(gcd(10))

### Example 2 ###

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
min_num = min(a, b)
for i in range(1, min_num + 1):
    if a % i == 0 and b % i == 0:
        gdc = i
print(gdc)

# Example 3 ###

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
while b != 0:
    a, b = b, a % b
print(a)
"""

# LCM of two numbers
"""
input : 8 ,10
output : 40

### Example 1 ###

def lcm(a, b):
    return (a * b) // math.gcd(a, b)
print(lcm(8, 10))

### Example 2 ###

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
lcm = (a * b) // math.gcd(a, b)
print(lcm)
"""

# Check Perfect Number
""" 
def check_perfect_number(n):
    s = 0
    for i in range(1, n//2 + 1):
        if n % i == 0:
            s += i
    return "Perfect Number" if s == n else "Not a Perfect Number"
print(check_perfect_number(int(input("Enter a number: "))))
"""

# Leet Code 1979 : Find Greatest Common Divisor of Array
"""
def find_gcd(nums):
    from math import gcd
    from functools import reduce
    return reduce(gcd, nums)
print(find_gcd([2, 4, 6, 8, 10]))
"""
