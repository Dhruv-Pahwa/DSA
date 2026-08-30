# ==========================================
# RECURSION USING PARAMETERS
# ==========================================

# Print x n times using recursion
def print_x(x, n):
    if n == 0:
        return

    print(x)
    print_x(x, n - 1)

print_x(15, 4)


# ==========================================
# PRINT 1 TO N — HEAD RECURSION
# ==========================================

def print_1_to_n(i, n):
    if i > n:
        return

    print(i)
    print_1_to_n(i + 1, n)

print_1_to_n(1, 4)


# ==========================================
# PRINT N TO 1 — HEAD RECURSION
# ==========================================

def print_n_to_1(n):
    if n == 0:
        return

    print(n)
    print_n_to_1(n - 1)

print_n_to_1(4)


# ==========================================
# PRINT N TO 1 — TAIL RECURSION
# ==========================================

def print_n_to_1_tail(n):
    if n == 0:
        return

    print_n_to_1_tail(n - 1)
    print(n)

print_n_to_1_tail(4)


"""
RECURSION USING PARAMETERS
==========================

Previously, a global variable like count was used
to control recursion.

That was only for understanding.

Normally, recursion is done using PARAMETERS.


PRINT X N TIMES
===============

Question:
Given x and n, print x exactly n times.

Example:
x = 15
n = 4

Output:
15
15
15
15

Logic:
- Base condition: n == 0
- Print x
- Call function with n - 1

Pattern:
print(x)
function(x, n - 1)


PRINT 1 TO N
============

Use two parameters:
i = current number
n = limit

Base condition:
if i > n:
    return

Print i and call:
function(i + 1, n)

Example:
print_1_to_n(1, 4)

Output:
1
2
3
4

This is HEAD RECURSION because:

Work → Recursive Call


PRINT N TO 1
============

Start from n and decrease it.

Base condition:
n == 0

Print n and call:
function(n - 1)

Example:
n = 4

Output:
4
3
2
1

This is HEAD RECURSION:

Work → Recursive Call


TAIL RECURSION / BACKTRACKING
=============================

In Tail Recursion, the recursive call comes
BEFORE the work.

Pattern:

Recursive Call → Work

Example:
function(n - 1)
print(n)

For n = 4:

Recursive calls:
4 → 3 → 2 → 1 → 0

Then while returning:
1 → 2 → 3 → 4

So output:
1
2
3
4


RECURSION TREE
==============

For print_1_to_n(1, 4):

function(1, 4)
    ↓
function(2, 4)
    ↓
function(3, 4)
    ↓
function(4, 4)
    ↓
function(5, 4)
    ↓
return

Always dry-run recursive questions and build
the recursion tree to understand which function
calls which function.


HEAD vs TAIL
============

HEAD RECURSION:
Work → Call

Example:
print(n)
function(n - 1)


TAIL RECURSION:
Call → Work

Example:
function(n - 1)
print(n)


BACKTRACKING
============

Go deeper first → reach base condition →
return backward → perform the remaining work.

The transcript also gives the homework:
Print 1 to N using TAIL RECURSION.

That means:
- Call the function first
- Print afterwards
- Do NOT use the head-recursion approach.
"""