class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        q=deque()
        seen=set()
        maxlen=0
        for ch in s:
            while ch in seen :
                removed=q.popleft()
                seen.remove(removed)
            q.append(ch)
            seen.add(ch)
            maxlen=max(maxlen,len(q))
        return maxlen
