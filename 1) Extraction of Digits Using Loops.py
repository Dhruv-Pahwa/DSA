n=int(input("Enter a number: "))
num=n
while num>0:
    last=num%10
    print(last,end=" ")
    num=num//10

"""
DIGIT EXTRACTION

Digit extraction means extracting digits from RIGHT to LEFT.

Example: n = 5873
Extracted: 3 → 7 → 8 → 5

% 10 → extracts the LAST digit
// 10 → removes the LAST digit

Example:
5873 % 10 = 3
5873 // 10 = 587

587 % 10 = 7
587 // 10 = 58

58 % 10 = 8
58 // 10 = 5

5 % 10 = 5
5 // 10 = 0

IMPORTANT PATTERN:
while num > 0:
    last_digit = num % 10    → extract
    num = num // 10           → remove
"""