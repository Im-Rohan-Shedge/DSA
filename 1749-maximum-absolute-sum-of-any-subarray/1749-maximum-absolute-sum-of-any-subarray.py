class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        smax=0
        smin=0
        cmax=float("-inf")
        cmin=float("inf")
        for n in nums:
            cmax=max(n,cmax+n)
            smax=max(smax,cmax)

            cmin=min(n,cmin+n)
            smin=min(smin,cmin)

        return max(smax,abs(smin))    