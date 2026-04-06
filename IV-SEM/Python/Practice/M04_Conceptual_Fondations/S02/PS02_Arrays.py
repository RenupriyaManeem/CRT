# Array
"""
1) 
2)
3)Find max and min element?
4)Find Second largest
"""

# List Comprehension (with out using built in function and slice range)
"""
###  Example 1 ###
#input : [12,45,36,78,96] 
#output : [96,78,36,45,12]

li = [12,45,36,78,96] 
res = []
stop = -1 * (len(li)+1)
for i in range(-1,stop,-1):
    res.append(li[i])
print(res)

### Example 2 ### 
res1 = [li[i] for in range(-1,stop,-1)]
print(res1)

# using swapping technique
li = [12,45,36,78,96] 
n = len(li)
for i in range(n//2):
    li[i],li[n-1] = li[n-1-i],li[i]
print("After reversing:",li)

### Example 4 ###
li = [12,45,36,78,96] 
res =  []
for ele in li:
    #res.insert(0,ele)
    res = [ele] + res
print(res)
""" 

# check if an array is sorted
"""
#input : [12,23,45,56,69,100]
#output : True

#input : [12,45,36,78,96]
#output : False

def check_sorted(nums):
    for i in range(len(nums)-1):
        if nums[i] > nums[i+1]:
            return False
    return True
print(check_sorted([12,23,45,56,69,100]))
print(check_sorted([12,45,36,78,96]))
"""

# Count Frequency of elements
"""
#input : [1,2,3,4,1,2,5,6,2,4]
#output : {1:2,2:3,3:1,4:2,5:1}

li = [1,2,3,4,1,2,5,2,4]
res = {}
for num in li:
    if num in res:
        res[num] += 1
    else:
        res[num] = 1
print(res)
"""