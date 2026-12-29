class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h = {}
        j = {}

        for i in s:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1

        for i in t:
            if i in j:
                j[i] += 1
            else:
                j[i] = 1

        return h == j