class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)

        max_sum = float('-inf')
        min_sum = float('inf')

        curr_max = 0
        curr_min = 0

        for n in nums:
            curr_max = max(n, curr_max + n)
            max_sum = max(max_sum, curr_max)

            curr_min = min(n, curr_min + n)
            min_sum = min(min_sum, curr_min)

        # All elements are negative
        if max_sum < 0:
            return max_sum

        return max(max_sum, total - min_sum)