"""
# ==========================================
# SECOND LARGEST ELEMENT
# ==========================================

PROBLEM
=======

Find the second largest element in an array.

Example:
[55, 32, -55, 45, 32, 97, 88, 21]

Largest = 97
Second Largest = 88


# ==========================================
# METHOD 1: BRUTE FORCE
# ==========================================

1. Sort the array.
2. Second largest will be at index -2.

TIME:
O(n log n)

SPACE:
Depends on sorting.


# ==========================================
# METHOD 2: BETTER - TWO PASSES
# ==========================================

Use two variables:

largest = -infinity
second_largest = -infinity

PASS 1:
Find the largest element.

PASS 2:
Find the largest element that:
- is smaller than largest
- is not equal to largest

TIME:
O(n)

SPACE:
O(1)


# ==========================================
# METHOD 3: OPTIMAL - SINGLE PASS
# ==========================================

Use:
largest = -infinity
second_largest = -infinity

Go through the array only once.

If current number > largest:
    second_largest = largest
    largest = current number

Otherwise, if current number > second_largest
AND current number != largest:
    second_largest = current number


IMPORTANT:
When a new largest is found,
the old largest becomes the second largest.


TIME:
O(n)

SPACE:
O(1)


CORE IDEA:
LARGEST → SECOND LARGEST
"""


# ==========================================
# OPTIMAL SOLUTION
# ==========================================

def second_largest(nums):

    largest = float("-inf")
    second_largest = float("-inf")

    for i in range(len(nums)):

        if nums[i] > largest:
            second_largest = largest
            largest = nums[i]

        elif nums[i] > second_largest and nums[i] != largest:
            second_largest = nums[i]

    return second_largest


nums = [55, 32, -55, 45, 32, 97, 88, 21]

print(second_largest(nums))