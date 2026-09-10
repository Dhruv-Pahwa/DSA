"""
# ==========================================
# MERGE SORT
# ==========================================

MERGE SORT
==========

Merge Sort uses DIVIDE AND CONQUER.

1. Divide the array into two halves.
2. Keep dividing until single elements remain.
3. Merge the smaller arrays in sorted order.
4. Continue merging until the full array is sorted.

MERGING TWO SORTED ARRAYS:
- Use two pointers: i and j.
- Compare both elements.
- Put the smaller element into result.
- Move that pointer forward.
- Add remaining elements at the end.


BASE CASE:
If len(nums) <= 1:
    return nums

A single element is already sorted.


TIME COMPLEXITY:
O(n log n)

SPACE COMPLEXITY:
O(n)


CORE IDEA:
DIVIDE → SORT → MERGE
"""

# ==========================================
# MERGE TWO SORTED ARRAYS
# ==========================================

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# ==========================================
# MERGE SORT
# ==========================================

def merge_sort(nums):
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2

    left = nums[:mid]
    right = nums[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)


nums = [3, 1, 6, 2, 8, 4, 7]

print(merge_sort(nums))