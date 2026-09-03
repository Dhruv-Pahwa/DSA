"""
# ==========================================
# FIBONACCI NUMBER USING RECURSION
# ==========================================

FIBONACCI
=========

Fibonacci series:
0, 1, 1, 2, 3, 5, 8, 13, ...

Each number is the sum of the previous two numbers.

F(n) = F(n - 1) + F(n - 2)


BASE CASE:
F(0) = 0
F(1) = 1

If n == 0 or n == 1, return n.


RECURSIVE CASE:
return fibonacci(n - 1) + fibonacci(n - 2)


EXAMPLE:
F(5)
= F(4) + F(3)
= 3 + 2
= 5


TIME COMPLEXITY:
O(2^n)

SPACE COMPLEXITY:
O(2^n) according to the lecture
(recursion stack depth itself is O(n))


CORE IDEA:
BASE CASE → n = 0/1
RECURSIVE CASE → F(n-1) + F(n-2)
"""

# ==========================================
# FIBONACCI USING RECURSION
# ==========================================

def fibonacci(n):
    if n == 0 or n == 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


n = int(input("Enter n: "))
answer = fibonacci(n)

print(f"The {n}th Fibonacci number is {answer}")