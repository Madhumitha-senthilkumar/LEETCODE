# Given an integer array nums, find a subarray that has the largest product, and return the product.

# The test cases are generated so that the answer will fit in a 32-bit integer.

# Note that the product of an array with a single element is the value of that element.

 

# ​​​​​​​Example 1:

# Input:
#  nums = [2,3,-2,4]
# Output: 6
# Explanation: [2,3] has the largest product 6.
# Example 2:

# Input: nums = [-2,0,-1]
# Output: 0
# Explanation: The result cannot be 2, because [-2,-1] is not a subarray.

class Solution(object):
    def maxProduct(self, nums):
        maximum = nums[0]
        minimum = nums[0]
        answer = nums[0]

        for i in range(1, len(nums)):

            if nums[i] < 0:
                maximum, minimum = minimum, maximum

            maximum = max(nums[i], maximum * nums[i])
            minimum = min(nums[i], minimum * nums[i])

            answer = max(answer, maximum)

        return answer
