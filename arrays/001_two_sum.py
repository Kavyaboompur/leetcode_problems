"""
LeetCode #1: Two Sum
Topic: Arrays, HashMap
Difficulty: Easy
"""

def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


# Test Example
nums = [2, 7, 11, 15]
target = 9

result = two_sum(nums, target)

print("Input:", nums)
print("Target:", target)
print("Output:", result)