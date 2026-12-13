class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        sum=0
        maxsum=float('-inf')
        for n in nums:
            sum+=n
            maxsum=max(maxsum,sum)
            if sum<0:
                sum=0
        return maxsum