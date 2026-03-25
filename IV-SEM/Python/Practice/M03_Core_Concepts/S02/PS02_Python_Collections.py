#Collections in Python
"""
1) List : ordered, mutable, allows duplicate elements
2) Tuple : ordered, immutable, allows duplicate elements
3) Set : unordered, mutable, does not allow duplicate elements
4) Dictionary : unordered, mutable, does not allow duplicate keys
5) String : ordered, immutable, allows duplicate characters
"""

# Creating a List
"""
a = [10, 20, 30, 40, 50]
print(a) 
b = list((10, 20, 312))
print(b)
"""

# Accessing List Elements
"""
a = [10, 20, 30, 40, 50]
print(a[0]) 
print(a[-1]) 
"""

# Creating list with repeated elements
"""
a = [10, 20, 30, 40, 50]
print(a*2) 
"""

# Adding elements to a List
"""
a = [10, 20, 30, 40, 50]
a.append(60)
print(a)
a.insert(2, 25)
print(a)
"""

# Removing elements from a List
"""
a = [10, 20, 30, 40, 50]
a.remove(30)
print(a)
a.pop(2)
print(a)
"""

# Slicing a List
"""
a = [10, 20, 30, 40, 50]
print(a[0:])
print(a[2:])
"""

# Reversing a List using slicing
"""
a = [10, 20, 30, 40, 50]
print(a[::-1])
"""

# leet code : 169. Majority Element
"""
def majorityElement(nums):
    count = {}
    for num in nums:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    for key, value in count.items():
        if value > len(nums) // 2:
            return key
nums = [2, 2, 1, 1, 1, 2, 2]
print(majorityElement(nums))
"""

# leet code : 88. Merge Sorted Array 
"""
def merge(nums1, m, nums2, n):
    nums1[m:] = nums2
    nums1.sort()
nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3
merge(nums1, m, nums2, n)
print(nums1)
"""
# leet code : 217. Contains Duplicate
"""
def containsDuplicate(nums):
    return len(nums) != len(set(nums))
nums = [1, 2, 3, 1]
print(containsDuplicate(nums))
"""

# Creation of set
"""
a = {10, 20, 30, 40, 50}
print(a)
b = set((10, 20, 30, 40, 50))
print(b)
"""

# Accessing set elements
"""
t = (10, 20, 30, 40, 50)
print(t)
t1 = tuple((10, 20, 30, 40, 50))
print(t1)
print(t[0])
print(t[-1])
print(t + t1)
print(tuple(t,t1))
print(t * 3)
print(t[0:])
print(t1[1:3])
del t
print(t)
"""

# leet code : 349. Intersection of Two Arrays
"""
def intersection(nums1, nums2):
    return list(set(nums1) & set(nums2))
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
print(intersection(nums1, nums2))
"""

# leet code : 657. Robot Return to Origin
"""
class solution:
    def judgeCircle(moves):
        pos = (0,0)
        for move in moves:
            if move == 'U':
                pos = (pos[0], pos[1] + 1)
            elif move == 'D':
                pos = (pos[0], pos[1] - 1)  
            elif move == 'L':
                pos = (pos[0] + 1, pos[1])
            elif move == 'R':
                pos = (pos[0] - 1, pos[1])
        return pos == (0, 0)
    moves = "UD"
    print(solution.judgeCircle(moves))
"""

# Dictionary in Python
"""
1) Definition : It is collection of data stores in the forms of ke amd values pair keys are unique
2) Creating a Dictionary : ({}, dict())
3) Accessing Dictionary Elements : dict[key]
4) Adding elements to a Dictionary : dict[key] = value
5) Removing elements from a Dictionary : del dict[key],pop(key),clear()
"""

# Creating a Dictionary
"""
d = {"name": "John", "age": 30, "city": "New York"}
print(d)
d1 = dict(name="John", age=30, city="New York")
print(d1)
"""

# Accessing Dictionary Elements
"""
d = {"name": "John", "age": 30, "city": "New York"}
print(d["name"])
print(d.get("age"))
"""

# Adding elements to a Dictionary
"""
d = {"name": "John", "age": 30, "city": "New York"}
d["country"] = "USA"
print(d)
"""

# Removing elements from a Dictionary
"""
d = {"name": "John", "age": 30, "city": "New York"}
del d["age"]
print(d)
d.pop("city")
print(d)
d.clear()
print(d)
"""

# change the value of a key in a Dictionary
"""
d = {"name": "John", "age": 30, "city": "New York"}
d["age"] = 31
print(d)
"""

# leet code : 242. Valid Anagram
"""
def isAnagram(s, t):
    lens(s) != len(t):
        return False
    d = {}
    for char in s:
        if char in d:
            d[char] += 1
        else:
            d[char] = 1
    for char in t:
        if char in d:
            d[char] -= 1
        else:
            return False
    for key in d:
        if d[key] != 0:
            return False
    return True

"""