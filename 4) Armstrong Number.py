n=153
num=n
total=0
nod=len(str(n))
while num>0:
    last=num%10
    total+=last**nod
    num=num//10
print(total==n)

"""
ARMSTRONG NUMBER
================

A number is Armstrong if:
Sum of (each digit ^ number of digits) == original number.

Example:
153 → 3 digits
1³ + 5³ + 3³
= 1 + 125 + 27
= 153 → Armstrong

LOGIC:
1. Find number of digits.
2. Extract each digit using % 10.
3. Add digit ^ number_of_digits to total.
4. Remove digit using // 10.
5. Compare total with original number.

TIME COMPLEXITY:
O(log₁₀ n)

SPACE COMPLEXITY:
O(1)
"""