def bubble_sort(nums):
    n=len(nums)
    for i in range(n-2, -1, -1):
        for j in range(i+1):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                print(nums) 
                 
nums = [5, 7, 8, 4, 1, 6]
print(f"before bubble sort: {nums}")
bubble_sort(nums)
print(f"after bubble sort: {nums}")

"""
# ==========================================
# BUBBLE SORT
# ==========================================

BUBBLE SORT
===========

Bubble Sort works by comparing ADJACENT elements
and swapping them if they are in the wrong order.

For ASCENDING ORDER:
if nums[j] > nums[j + 1]:
    swap them

After every pass, the LARGEST unsorted element
moves to the right side.

This is why it is called "Bubble Sort".


APPROACH:
1. Start from the beginning.
2. Compare adjacent elements.
3. Swap if the left element is greater.
4. Continue until the end of the unsorted part.
5. After one pass, the largest element is fixed.
6. Repeat for the remaining elements.


BASIC TIME COMPLEXITY:
Worst Case  → O(n²)
Average Case → O(n²)

BEST CASE:
O(n) only with the OPTIMIZED FLAG approach.

If the array is already sorted:
- No swaps occur.
- We can stop early using a flag.


SPACE COMPLEXITY:
O(1)

Bubble Sort works IN-PLACE and uses only a
constant amount of extra space.


CORE IDEA:
COMPARE ADJACENT → SWAP → LARGEST BUBBLES RIGHT


IMPORTANT:
For descending order, reverse the comparison condition.
"""