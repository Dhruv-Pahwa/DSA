# ==========================================
# RECURSION
# ==========================================

# Basic recursion example
def function():
    if count == 4:
        return

    print("Anirudh")
    count += 1
    function()


# ==========================================
# HEAD RECURSION
# ==========================================

count = 0

def head_recursion():
    global count

    if count == 4:
        return

    print("Anirudh")
    count += 1
    head_recursion()

head_recursion()


# ==========================================
# TAIL RECURSION
# ==========================================

count = 0

def tail_recursion():
    global count

    if count == 4:
        return

    count += 1
    tail_recursion()
    print("Anirudh")

tail_recursion()


"""
RECURSION
=========

Recursion = a function calling itself.

A recursive function MUST have a BASE CONDITION
to stop the recursion.

Without a base condition:
→ Function keeps calling itself
→ Stack keeps filling
→ Recursion Error / Stack Overflow


BASE CONDITION
==============

The condition that stops recursion.

Example:
if count == 4:
    return

return stops the current function call.


STACK
=====

Every function call is stored in stack memory.

As recursion goes deeper, stack size increases.
When a function finishes, it is removed from the stack.


HEAD RECURSION
==============

Work is done BEFORE the recursive call.

Pattern:
Work → Recursive Call

Example:
print()
function()

Output happens while going deeper into recursion.


TAIL RECURSION
==============

Recursive call happens BEFORE the work.

Pattern:
Recursive Call → Work

Example:
function()
print()

Work happens while coming back from recursion.


BACKTRACKING
============

Go deeper → Reach base condition → Come back → Work

The pending work is performed while returning
from the recursive calls.


RECURSION TREE
==============

Shows how recursive calls are made.

function()
    ↓
function()
    ↓
function()
    ↓
base condition
    ↓
return


TIME COMPLEXITY
===============

For n recursive calls:
O(n)


SPACE COMPLEXITY
================

Recursive calls occupy stack space.

Maximum recursion depth = n

O(n)


CORE DIFFERENCE
===============

HEAD:
Work → Call

TAIL:
Call → Work
"""