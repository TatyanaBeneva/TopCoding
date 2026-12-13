def minimumOperations(nums):
    """
    :type nums: List[int]
    :rtype: int
    """

    def find_min(nums):
        for i in range(len(nums)):
            if nums[i] > 0:
                return nums[i]

        return 0

    nums = sorted(nums)
    count = 0
    index = 0
    x = find_min(nums)

    while nums[-1] > 0:
        if nums[index] > 0:
            nums[index] -= x


        index += 1

        if index == len(nums):
            index = 0
            x = find_min(nums)
            count += 1

    return count

print(minimumOperations([1,5,0,3,5]))

# You are given a non-negative integer array nums. In one operation, you must:
#
# Choose a positive integer x such that x is less than or equal to the smallest non-zero element in nums.
# Subtract x from every positive element in nums.
# Return the minimum number of operations to make every element in nums equal to 0.
#
#
#
# Example 1:
#
# Input: nums = [1,5,0,3,5]
# Output: 3
# Explanation:
# In the first operation, choose x = 1. Now, nums = [0,4,0,2,4].
# In the second operation, choose x = 2. Now, nums = [0,2,0,0,2].
# In the third operation, choose x = 2. Now, nums = [0,0,0,0,0].
# Example 2:
#
# Input: nums = [0]
# Output: 0
# Explanation: Each element in nums is already 0 so no operations are needed.
#
#
# Constraints:
#
# 1 <= nums.length <= 100
# 0 <= nums[i] <= 100