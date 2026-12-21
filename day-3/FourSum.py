nums = [1, 0, -1, 0, -2, 2]
target = 0
nums.sort()
result = []
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        left = j+1
        right = len(nums)-1

        while left < right:
            total = nums[i] + nums[j] + nums[left] + nums[right]

            if total == target:
                temp = [nums[i], nums[j], nums[left], nums[right]]

                if temp not in result:
                    result.append(temp)

                left += 1
                right -= 1

            elif total < target:
                left += 1

            else:
                right -= 1

print(result)