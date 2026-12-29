class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s[::-1] == s:
            return True

        left, right = 0, len(s)-1

        while left < right:
            if s[left] != s[right]:
                skipL = s[left+1: right+1]
                skipR = s[left : right]
                return skipL == skipL[::-1] or skipR[::-1] == skipR
            left, right = left + 1, right - 1
        return True