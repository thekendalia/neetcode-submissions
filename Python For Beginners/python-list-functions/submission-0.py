from typing import List # this is used to add type hints for List type

def get_sum(nums: List[int]) -> int:
    sums = 0
    for i in nums:
        sums = sums + i
    return sums

def get_min(nums: List[int]) -> int:
    minimum = nums[0]
    for i in nums:
        if minimum > i:
            minimum = i
    return minimum


def get_max(nums: List[int]) -> int:
    minimum = nums[0]
    for i in nums:
        if minimum < i:
            minimum = i
    return minimum

# do not modify below this line
print(get_sum([1, 2, 3, 4, 5]))
print(get_sum([5, 4, 5, 6]))

print(get_min([7, 3, 4, 5]))
print(get_min([5, 4, 5, 6]))

print(get_max([7, 3, 4, 5]))
print(get_max([5, 4, 5, 6]))
