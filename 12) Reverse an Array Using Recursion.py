# ==========================================
# REVERSE AN ARRAY USING RECURSION
# ==========================================

def reverse_array(nums, left, right):
    if left >= right:
        return

    nums[left], nums[right] = nums[right], nums[left]

    reverse_array(nums, left + 1, right - 1)


nums = [5, 7, 6, 2, 3, 1, 9, 8, 4]

reverse_array(nums, 0, len(nums) - 1)

print(nums)

"""
REVERSE ARRAY USING RECURSION
=============================

Goal:
Reverse an entire array or a specific part of it.

Use two pointers:
- left → starts from beginning
- right → starts from end

LOGIC:
1. If left >= right → stop.
2. Swap nums[left] and nums[right].
3. Move left forward → left + 1.
4. Move right backward → right - 1.
5. Repeat using recursion.

Example:
[5, 7, 6, 2, 3, 1, 9, 8, 4]

Swap first and last:
[4, 7, 6, 2, 3, 1, 9, 8, 5]

Then:
left + 1
right - 1

Continue until:
left >= right


BASE CONDITION:
left >= right

This handles both cases:
- left == right → middle element
- left > right → pointers have crossed


PARTIAL ARRAY:
To reverse only a specific part,
pass the required left and right indices.

Example:
reverse_array(nums, 2, 5)


IN-PLACE:
The array is modified directly.
No extra array is created.


TIME COMPLEXITY:
O(n)

More precisely, about n / 2 swaps,
which is O(n).


SPACE COMPLEXITY:
O(n)

The recursive function calls are stored
in the recursion stack.


CORE IDEA:
SWAP → LEFT + 1 → RIGHT - 1 → RECURSE
"""
