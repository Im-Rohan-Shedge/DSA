class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        cmax = 0
        cmin = 0
        total = sum(nums)
        maxsum = float("-inf")
        minsum = float("inf")
        for n in nums:
            cmax = max(n, cmax + n)
            maxsum = max(maxsum, cmax)

            cmin = min(n, cmin + n)
            minsum = min(minsum, cmin)

        if maxsum < 0:
            return maxsum

        return max(maxsum, total - minsum)
