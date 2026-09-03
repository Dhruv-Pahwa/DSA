# ==========================================
# CHECK IF A STRING IS PALINDROME
# ==========================================

"""
PALINDROME
==========

A palindrome is a string that reads the same
from LEFT TO RIGHT and RIGHT TO LEFT.

Examples:
"niti n" -> Palindrome
"mom"    -> Palindrome
"abcde"  -> Not Palindrome


APPROACH 1 — ITERATIVE / TWO POINTER
====================================

Use two pointers:
- left  -> starts at 0
- right -> starts at len(s) - 1

Compare:
s[left] == s[right]

If different:
→ return False

If same:
→ left += 1
→ right -= 1

Continue until:
left >= right

If no mismatch is found:
→ return True


TIME COMPLEXITY:
O(n / 2) = O(n)

SPACE COMPLEXITY:
O(1)


APPROACH 2 — RECURSION
======================

Use the same two-pointer logic,
but perform the comparison recursively.

BASE CASE:
If left >= right:
→ return True

If s[left] != s[right]:
→ return False

Otherwise:
→ call the function again with
   left + 1 and right - 1

The returned True/False value
propagates back through all calls.


TIME COMPLEXITY:
O(n / 2) = O(n)

SPACE COMPLEXITY:
O(n / 2) = O(n)
because of the recursion stack.


CORE IDEA:
COMPARE → MOVE INWARD → REPEAT

If any pair is different → False
If all pairs match → True
"""


# ==========================================
# APPROACH 1 — ITERATIVE
# ==========================================

def is_palindrome(s):

    n = len(s)
    left = 0
    right = n - 1

    while left < right:

        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


s = "niti n"
print(is_palindrome(s))


# ==========================================
# APPROACH 2 — RECURSION
# ==========================================

def is_palindrome_recursive(s, left, right):

    if left >= right:
        return True

    if s[left] != s[right]:
        return False

    return is_palindrome_recursive(s, left + 1, right - 1)


s = "nitin"

print(is_palindrome_recursive(s, 0, len(s) - 1))