import heapq
from collections import Counter
from functools import reduce 
with open("input.txt", "r") as file:
    nums = [int(line.strip()) for line in file]

nums = Counter(nums)
print(reduce(lambda acc, curr: acc * curr, heapq.nlargest(3, nums, key=nums.get), 1))
print(reduce(lambda acc, curr: acc * curr, heapq.nsmallest(3, nums, key=nums.get), 1))

