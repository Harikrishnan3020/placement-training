nums = [100, 4, 200, 1, 3, 2]
nums = set(nums)
longest = 0
for i in nums:
    if i - 1 not in nums:
        count = 1
        num = i
        while num + 1 in nums:
            num += 1
            count += 1
        longest = max(longest, count)
print(longest)