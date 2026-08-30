nums = [5, 6, 7, 7, 1, 9, 1, 1, 5, 1, 1]

frequency_map = {}

for i in range(len(nums)):
    if nums[i] in frequency_map:
        frequency_map[nums[i]] += 1
    else:
        frequency_map[nums[i]] = 1

print(frequency_map)

nums = [5, 6, 7, 7, 1, 9, 1, 1, 5, 1, 1]

hash_map = {}

for i in range(len(nums)):
    hash_map[nums[i]] = hash_map.get(nums[i], 0) + 1

print(hash_map)

"""
FREQUENCY MAP
=============

A frequency map stores:
element → number of times it appears

Example:
nums = [5, 6, 7, 7, 1, 9, 1, 1, 5, 1, 1]

Result:
{
    5: 2,
    6: 1,
    7: 2,
    1: 5,
    9: 1
}

METHOD 1:
- Create an empty dictionary.
- For every element:
  - If it exists → increase its frequency by 1.
  - Otherwise → add it with frequency 1.

METHOD 2 — .get() [Python approach]:
- map.get(key, 0) returns the existing frequency.
- If key doesn't exist, it returns 0.
- Then add 1.

TIME COMPLEXITY:
O(n) average

SPACE COMPLEXITY:
O(n) worst case
"""