"""
# ==========================================
# INSERTION SORT
# ==========================================

INSERTION SORT
==============

Insertion Sort places each element at its CORRECT
POSITION in the already sorted part of the array.

The left portion is kept SORTED while we traverse
the array from left to right.


APPROACH:
1. Start from index 1 because a single element is
   already sorted.
2. Store the current element in `key`.
3. Set `j = i - 1`.
4. Move backwards while:
   - j >= 0
   - nums[j] > key
5. Shift nums[j] one position to the right.
6. Decrease j.
7. Place `key` at nums[j + 1].


IMPORTANT:
Insertion Sort SHIFTs elements instead of repeatedly
swapping them.

EXAMPLE:
[3, 5, 6, 4]

key = 4

6 > 4 → shift 6
5 > 4 → shift 5
3 > 4 → stop

Place 4 at the correct position:
[3, 4, 5, 6]


TIME COMPLEXITY:
Worst Case  → O(n²)
Average Case → O(n²)

SPACE COMPLEXITY:
O(1)


CORE IDEA:
KEY → COMPARE BACKWARDS → SHIFT → INSERT


NOTE:
The lecture demonstrates ASCENDING order.
For DESCENDING order, reverse the comparison condition.
"""

# ==========================================
# INSERTION SORT
# ==========================================

def insertion_sort(nums):
    n = len(nums)

    for i in range(1, n):
        key = nums[i]
        j = i - 1

        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1

        nums[j + 1] = key


nums = [3, 5, 6, 4, 8, 9, 10, 7, 1]

insertion_sort(nums)

print(nums)