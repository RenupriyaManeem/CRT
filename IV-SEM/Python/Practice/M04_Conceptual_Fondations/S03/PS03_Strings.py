"""Strings in Python"""

# String : Collection of characters enclose '' or " " ''' ''' or """ """
"""
s = "python"
print(s[2])
print(s[1:]) 
print(s.capitalize())
print(s)
# s[0] = 'P' # TypeError: 'str' object does not support item assignment
s = s.replace('p','P')
print(s)
"""

# Reverse a string without using built-in functions and slice range
"""
#input : "python"
#output : "nohtyp"

### Example 1 ###
s = input("Enter a string: ")
res = ""
stop = -1 * (len(s)+1)
for i in range(len(s)-1,stop,-1):
    res += s[i]
print(res)

### Example 2 ###
s = input("Enter a string: ")
res = ""
for ch in s:
    res = ch + res
print(res)

### Example 3 ###
def reverse_string(s):
    res = ""
    for ch in s:
        res = ch + res
    return res
print(reverse_string("python"))

### Example 4 ###
def palindrome(s):
    return s == reverse_string(s) 
print(palindrome("madam"))
print(palindrome("python"))
"""

# Count frequency of characters in a string
"""
def frequency_count(s):
    d = {}
    for ch in s:
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
    return d
print(frequency_count("hello world"))
"""

# Check if two strings are anagrams
"""
def anagram(s1,s2):
    return frequency_count(s1) == frequency_count(s2)  
print(anagram("listen","silent"))
print(anagram("hello","world"))
"""

#Leet code : 242. Valid Anagram
"""
def isAnagram(s,t):
    return frequency_count(s) == frequency_count(t)
print(isAnagram("listen","silent"))
print(isAnagram("hello","world"))
"""

#Leet code : 165 . Compare Version Numbers
""" 
def compareVersion(version1, version2):
    v1 = version1.split('.')
    v2 = version2.split('.')
    n1 = len(v1)
    n2 = len(v2)
    for i in range(max(n1,n2)):
        num1 = int(v1[i]) if i < n1 else 0
        num2 = int(v2[i]) if i < n2 else 0
        if num1 > num2:
            return 1
        elif num1 < num2:
            return -1
    return 0
print(compareVersion("1.0.0","1"))
print(compareVersion("1.0.1","1"))
print(compareVersion("1.0.0","1.0.0"))
"""
