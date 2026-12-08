nums1 = [1,2,3,4,5]
nums2 = [6,7,8,9,10,11,12,13,14,15,16,17]

nums = [*nums1, *nums2]
nums.sort()

l = len(nums)

if l % 2 == 0:
    n1, n2 = nums[l // 2 - 1], nums[l // 2]
    print(n1, n2)
    res = (n2 + n1) / 2

print(round(8.5))

res = nums[round(l / 2) - 1]

print(res)