"""
# ==========================================
# QUICK SORT
# ==========================================

QUICK SORT
==========

Quick Sort uses DIVIDE AND CONQUER.

MAIN IDEA:
1. Pick a pivot.
2. Put the pivot at its correct position.
3. Smaller elements → left side.
4. Larger elements → right side.
5. Repeat for left and right parts.


PIVOT:
You can choose:
- First element
- Last element
- Middle element
- Random element

In this lecture:
First element is used as pivot.


PARTITION:
Partition puts the pivot at its correct position.

Two pointers:
i → searches for element bigger than pivot
j → searches for element smaller than pivot

When both are found:
Swap nums[i] and nums[j].

When i and j overlap:
Swap pivot with nums[j].

Now the pivot is in its correct position.


QUICK SORT:
After partition:
- Left side → quick sort again
- Right side → quick sort again

Quick Sort works IN-PLACE.
It changes the same array instead of creating a new array.


BASE CASE:
if low < high:
    continue sorting

Otherwise, stop.


TIME COMPLEXITY:
Best Case   → O(n log n)
Average Case → O(n log n)
Worst Case  → O(n²)

Worst case happens when the pivot gives very unbalanced
partitions, such as already sorted/similar elements.


SPACE:
O(1) extra space
(excluding recursion stack)


CORE IDEA:
PICK PIVOT
→ PARTITION
→ PIVOT AT CORRECT POSITION
→ SORT LEFT
→ SORT RIGHT
"""


# ==========================================
# PARTITION
# ==========================================

def partition(nums, low, high):

    pivot = nums[low]

    i = low
    j = high

    while i < j:

        while nums[i] <= pivot and i <= high - 1:
            i += 1

        while nums[j] > pivot and j >= low + 1:
            j -= 1

        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]

    return j


# ==========================================
# QUICK SORT
# ==========================================

def quick_sort(nums, low, high):

    if low < high:

        p_index = partition(nums, low, high)

        quick_sort(nums, low, p_index - 1)

        quick_sort(nums, p_index + 1, high)


# ==========================================
# EXAMPLE
# ==========================================

nums = [4, 7, 1, 2, 8, 6, 3]

quick_sort(nums, 0, len(nums) - 1)

print(nums)