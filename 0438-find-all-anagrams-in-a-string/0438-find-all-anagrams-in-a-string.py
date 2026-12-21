class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []

        p_count = {}
        c = {}

        for ch in p:
            p_count[ch] = p_count.get(ch, 0) + 1

        for i in range(len(p)):
            ch = s[i]
            c[ch] = c.get(ch, 0) + 1

        result = []

        if c == p_count:
            result.append(0)

        for i in range(len(p), len(s)):
            l = s[i - len(p)]
            r = s[i]

            c[l] -= 1

            if c[l] == 0:
                del c[l]

            c[r] = c.get(r, 0) + 1

            if c == p_count:
                result.append(i - len(p) + 1)

        return result