# Hashing Basics
"""
--> Keys should be immutable -- Numeric DT,Bool,Str,Tuple
--> Keys should be unique 
"""

# Example 1: Hashing with immutable keys
"""
d = {1:'a',2:'b',3:'c',1:'z'}
print(d)
"""

# Leet code : 217. Contains Duplicate
"""
class Solution(object):
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))
print(Solution().containsDuplicate([1,2,3,1]))
print(Solution().containsDuplicate([1,2,3,4]))
"""

# Leet code : 349. Intersection of Two Arrays       
"""
class Solution(object):
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))
print(Solution().intersection([1,2,2,1],[2,2]))
print(Solution().intersection([1,2,3],[4,5,6]))
"""

# Leet code : 387. First Unique Character in a String
"""
class Solution(object):
    def firstUniqChar(self, s):
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        for i, ch in enumerate(s):
            if freq[ch] == 1:
                return i
        return -1
print(Solution().firstUniqChar("leetcode"))
print(Solution().firstUniqChar("loveleetcode"))
"""