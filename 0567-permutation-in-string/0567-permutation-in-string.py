class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1dict = {}
        s2dict = {}

        for ch in s1:
            s1dict[ch] = s1dict.get(ch, 0) + 1

        for i in range(len(s1)):
            ch = s2[i]
            s2dict[ch] = s2dict.get(ch, 0) + 1

        if s1dict == s2dict:
            return True

        for i in range(len(s1), len(s2)):
            l = s2[i - len(s1)]
            r = s2[i]

            s2dict[l] -= 1

            if s2dict[l] == 0:
                del s2dict[l]

            s2dict[r] = s2dict.get(r, 0) + 1

            if s2dict == s1dict:
                return True

        return False