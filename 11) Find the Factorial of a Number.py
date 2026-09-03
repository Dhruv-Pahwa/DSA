def factorial(num):
    if num==0 or num==1:
        return 1
    return num * factorial(num-1)

num = int(input("Enter a number to find its factorial: "))
print(f"The factorial of {num} is {factorial(num)}")

"""For example, factorial(5) works as:

5 x factorial(4)
5 x 4 x factorial(3)
5 x 4 x 3 x factorial(2)
5 x 4 x 3 x 2 x factorial(1)
5 x 4 x 3 x 2 x 1 = 120

Base condition: num == 0 or num == 1 → return 1
Recursive relation: num * factorial(num - 1)
Time: O(n)
Space: O(n) due to recursion stack."""