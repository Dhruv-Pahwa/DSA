n=int(input("Enter a number: "))
num=n
count=0
while num>0:
    last=num%10
    count+=1
    num=num//10
print("Number of digits:", count)

"""
COUNTING DIGITS
================

Problem: Find how many digits are present in a number.

LOOP APPROACH:
- Start count = 0
- While num > 0:
    count += 1
    num = num // 10
- Each loop removes one digit, so loop runs = number of digits.
- Return count.

Example: 5438 → 4 digits

ALTERNATIVE: LOG APPROACH
- Number of digits = int(log10(n)) + 1
- Example: 5438 → int(log10(5438)) + 1 = 4

TIME COMPLEXITY:
- Loop approach: O(log₁₀ n)
- Because the number is divided by 10 in every iteration.
- If divided by 2 → O(log₂ n)
- In general, dividing by k repeatedly → O(logₖ n)

SPACE COMPLEXITY:
- O(1)
- Only a constant number of variables are used.
"""