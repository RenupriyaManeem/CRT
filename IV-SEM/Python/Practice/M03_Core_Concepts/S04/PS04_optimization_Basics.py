#Check if there are any duplicates in the list
"""
input : [1,2,3,4,5,1]
output : True

input : [1,2,3,4,5]
output : False

### Example 1 ###

def check_duplicates(li):
    return len(li) != len(set(li))
print(check_duplicates([1,2,3,4,5,1]))
print(check_duplicates([1,2,3,4,5]))

#### Example 2 ###

def check_duplicates(li):
for i in range(len(li)):
    for j in range(i + 1, len(li)):
        if li[i] == li[j]:
            return True
    return False
li = [1, 2, 3, 4, 5, 1]
print(check_duplicates(li))

### Example 3 ###

def check_duplicates(li):
    s = set()
    for ele in li:
        if ele in s:
            return True
        s.add(ele)
    return False
li = [1, 2, 3, 4, 5, 1]
print(check_duplicates(li))
""" 