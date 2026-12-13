class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxprod=float('-inf')
        minprod=float('inf')
        oldmax=1
        oldmin=1
        gmax=float('-inf')        
        for n in nums:
            maxprod=max(n,oldmax*n,oldmin*n)
            minprod=min(n,oldmax*n,oldmin*n)
            oldmax=maxprod
            oldmin=minprod
            gmax=max(gmax,maxprod)
        return gmax