def twoSum(nums, target):

    for i in range(len(nums)):

        rem = target - nums[i]

        if rem in nums:

            j = nums.index(rem)

            if i != j:
                return [i, j]


nums = [2, 7, 11, 15]
target = 9

print(twoSum(nums, target))