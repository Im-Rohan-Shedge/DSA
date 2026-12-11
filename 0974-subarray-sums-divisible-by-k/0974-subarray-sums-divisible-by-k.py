class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        freq = defaultdict(int)
        freq[0] = 1
        rem = 0
        ans = 0
        prefixsum = 0
        for i in range(len(nums)):
            prefixsum += nums[i]
            rem = prefixsum % k
            ans += freq[rem]
            freq[rem] += 1

        return ans
