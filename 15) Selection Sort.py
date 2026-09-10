"""
# ==========================================
# SELECTION SORT
# ==========================================

SELECTION SORT
==============

Selection Sort repeatedly finds the minimum element
from the unsorted part and places it at the correct
position.

APPROACH:
1. Start from index i.
2. Assume i is the minimum index.
3. Search the remaining array using j.
4. If a smaller element is found, update min_index.
5. After the inner loop, swap nums[i] with
   nums[min_index].
6. Repeat for all positions.

EXAMPLE:
[5, 7, 8, 4, 1, 6]

First pass → minimum = 1 → swap with 5
[1, 7, 8, 4, 5, 6]

Second pass → minimum = 2 → swap with 7
[1, 2, 8, 4, 5, 6]

Continue until the array is sorted.


CODE STRUCTURE:
i → current position
min_index → index of minimum element
j → searches the unsorted portion


TIME COMPLEXITY:
O(n²)

Because the inner loop performs approximately:
n + (n-1) + (n-2) + ... comparisons.


SPACE COMPLEXITY:
O(1)

Only a constant number of variables are used.


CORE IDEA:
FIND MINIMUM → SWAP → MOVE TO NEXT POSITION

The lecture demonstrates sorting in ASCENDING order.
For DESCENDING order, the comparison logic needs to
be changed.
"""

# ==========================================
# SELECTION SORT
# ==========================================

def selection_sort(nums):
    n = len(nums)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j

        nums[i], nums[min_index] = nums[min_index], nums[i]


nums = [5, 7, 8, 4, 1, 6]

selection_sort(nums)

print(nums)