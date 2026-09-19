a = [1,2,3,4,5,6,7]
k = 3

k = k % len(a)

for _ in range(k):
    last = a[-1]

    for i in range(len(a)-1, 0, -1):
        a[i] = a[i-1]

    a[0] = last

print(a)

"""Time Complexity: O(n X k)
Space Complexity: O(1)"""