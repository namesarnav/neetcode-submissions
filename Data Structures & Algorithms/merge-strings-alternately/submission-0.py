class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = 0
        r = 0

        s = ''

        n = min(len(word1), len(word2))

        for i in range(n):
            s = s + word1[i]
            s = s + word2[i]

        if len(word1) < len(word2):
            s = s + word2[n:]
        
        elif len(word1) > len(word2):
            s = s + word1[n:]
            
        return s