from math import sqrt

def factors(n):
    result = []

    for i in range(1, int(sqrt(n)) + 1):
        if n % i == 0:
            result.append(i)

            if n // i != i:
                result.append(n // i)

    return result

num=int(input("Enter a number: "))
factors=[]
for i in range(1,num+1):
    if num%i==0:
        factors.append(i)
print("Factors of", num, "are:", factors)

result=[]
for i in range(1,num//2+1):
    if num%i==0:
        result.append(i)
result.append(num)
print("Factors of", num, "are:", result)

"""
FACTORS OF A NUMBER
===================

A factor is a number that divides n completely
with remainder 0.

Example:
10 → 1, 2, 5, 10
Prime number → only 1 and itself.

BRUTE FORCE:
Check every number from 1 to n.
Time: O(n)
Space: O(k), where k = number of factors.

BETTER APPROACH:
Only iterate from 1 to n // 2.
Every number after n // 2 cannot be a factor
except n itself.

Time: O(n)
Space: O(k)

OPTIMAL APPROACH — SQUARE ROOT:
If i is a factor of n, then n // i is also
a factor.

Example:
36 → (1,36), (2,18), (3,12), (4,9), (6,6)

Therefore, we only need to check from:
1 → √n

For every factor i:
- Add i
- Add n // i as its paired factor
- If i == n // i, add it only once.

Time Complexity: O(√n)
Space Complexity: O(k)
where k = number of factors.

Note:
The factors are not necessarily returned in sorted
order. Sort the result if sorted order is required.
"""