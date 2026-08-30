# ==========================================
# NUMBER HASHING
# ==========================================

nums = [5, 3, 2, 2, 1, 5, 5]
queries = [5, 7, 1, 9, 2]

# BRUTE FORCE APPROACH
for num in queries:
    count = 0

    for x in nums:
        if x == num:
            count += 1

    print(count)
    
# ==========================================
# OPTIMAL APPROACH — HASH LIST
# ==========================================

# Values are between 1 and 10
hash_list = [0] * 11 

# Pre-store frequencies
for num in nums:
    hash_list[num] += 1

# Fetch frequencies
for num in queries:
    if num < 1 or num > 10:
        print(0)
    else:
        print(hash_list[num])


# ==========================================
# DICTIONARY APPROACH
# ==========================================

frequency_map = {}

for num in nums:
    if num in frequency_map:
        frequency_map[num] += 1
    else:
        frequency_map[num] = 1

for num in queries:
    print(num, frequency_map.get(num, 0))


"""
NUMBER HASHING
==============

Hashing = PRE-STORING values so they can be
FETCHED quickly later.

BRUTE FORCE:
- For every query, traverse the entire nums list.
- Time Complexity: O(n * m)
- Space Complexity: O(1)

HASH LIST:
- Used when values are within a known small range.
- Use the number itself as the index.
- Pre-store: hash_list[num] += 1
- Fetch: hash_list[num]
- Time Complexity: O(n + m)
- Space Complexity: O(1) for fixed range 1 to 10.

DICTIONARY:
- Useful when values can be large or unrestricted.
- Pre-store frequencies in a dictionary.
- frequency_map.get(num, 0) returns frequency
or 0 if the key does not exist.
- Time Complexity: O(n + m) average
- Space Complexity: O(n)

CORE IDEA:
PRE-STORE → FETCH
""" 