
nums=[55, 32, -97, 99, 3, 67]

a=True
for i in range(len(nums)-1):
    if nums[i]>nums[i+1]:
        a=False
print(a)

n=len(nums)
def is_sorted(nums):
    for i in range(n-1):
        if nums[i] > nums[i+1]:
            print("Array is not sorted")
            return False
    return True

print(is_sorted(nums))

#TC: O(n)
#SC: O(1)