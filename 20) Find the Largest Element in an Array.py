"""
# ==========================================
# LARGEST ELEMENT IN AN ARRAY
# ==========================================

PROBLEM
=======

Given an array containing positive and negative integers,
return the largest element.


METHOD 1: START WITH 0
======================

largest = 0

Loop through the array:
- Compare current element with largest.
- Update largest if current element is bigger.

PROBLEM:
This fails when all elements are negative.

Example:
[-55, -32, -3, -7]

Correct answer = -3
But starting largest = 0 gives wrong answer.


METHOD 2: START WITH FIRST ELEMENT
==================================

Take the first element as the initial largest.

largest = nums[0]

Then compare every element with largest.

This works for:
- Positive numbers
- Negative numbers
- Mixed numbers


METHOD 3: START WITH -INFINITY
==============================

largest = float("-inf")

Then compare every element with largest.

This also works for positive, negative and mixed numbers.


TIME COMPLEXITY:
O(n)

SPACE COMPLEXITY:
O(1)


CORE IDEA:
INITIALIZE → COMPARE → UPDATE → RETURN
"""


# ==========================================
# METHOD 1: FIRST ELEMENT
# ==========================================

def largest_element(nums):
    largest = nums[0]

    for i in range(len(nums)):
        largest = max(largest, nums[i])

    return largest


nums = [55, 32, -97, 99, 3, 67]

print(largest_element(nums))


# ==========================================
# METHOD 2: IF-ELSE
# ==========================================

def largest_element(nums):
    largest = nums[0]

    for i in range(len(nums)):
        if nums[i] > largest:
            largest = nums[i]

    return largest


nums = [55, 32, -97, 99, 3, 67]

print(largest_element(nums))


# ==========================================
# METHOD 3: -INFINITY
# ==========================================

def largest_element(nums):
    largest = float("-inf")

    for num in nums:
        largest = max(largest, num)

    return largest


nums = [55, 32, -97, 99, 3, 67]

print(largest_element(nums))