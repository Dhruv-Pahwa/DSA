n=1111
num=n
rev=0
while num>0:
    last=num%10
    rev=rev*10+last
    num=num//10
print(rev==n)

"""
PALINDROME NUMBER

A palindrome reads the same from LEFT → RIGHT and RIGHT → LEFT.

Example:
12321 → Palindrome
1234  → Not a Palindrome

LOGIC:
1. Store the original number in another variable.
2. Extract each last digit using % 10.
3. Build the reverse:
   reverse = reverse * 10 + last_digit
4. Remove the last digit using // 10.
5. Compare original number with reverse.

If original == reverse → True
Otherwise → False

TIME COMPLEXITY:
O(log₁₀ n)
Because the number is repeatedly divided by 10.

SPACE COMPLEXITY:
O(1)
Only a constant number of variables are used.
"""