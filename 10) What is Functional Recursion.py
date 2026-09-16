# ==========================================
# PARAMETERIZED vs FUNCTIONAL RECURSION
# ==========================================


# ==========================================
# PARAMETERIZED RECURSION
# ==========================================

def sum_n(i, n, total):
    if i > n:
        print(total)
        return

    sum_n(i + 1, n, total + i)

sum_n(1, 10, 0)


"""
PARAMETERIZED RECURSION
=======================

- Carries the result using a parameter.
- Usually performs the work and then makes
  the recursive call.
- Example: sum of 1 to n.

Pattern:
sum = sum + i
recursive_call(i + 1, n, sum)

For n = 4:
0 → 1 → 3 → 6 → 10

The answer is printed at the base condition.
"""


# ==========================================
# FUNCTIONAL RECURSION
# ==========================================

def sum_n(n):
    if n == 1:
        return 1

    return n + sum_n(n - 1)

print(sum_n(10))


"""
FUNCTIONAL RECURSION
====================

- The function RETURNS a value.
- No separate total/result parameter is needed.
- The recursive result is used in the current
  function's calculation.

Flow:

f(n) = n + f(n - 1)

Example:
f(4)
= 4 + f(3)
= 4 + 3 + f(2)
= 4 + 3 + 2 + f(1)
= 4 + 3 + 2 + 1
= 10

BASE CONDITION:
f(1) = 1


PARAMETERIZED:
Work → Recursive Call

FUNCTIONAL:
Recursive Call → Return/Combine Result


TIME COMPLEXITY:
O(n)

SPACE COMPLEXITY:
O(n)

Space is O(n) because recursive calls are
stored in the call stack until the base case
is reached.
"""