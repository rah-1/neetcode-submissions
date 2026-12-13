class Solution:
    def longestPalindrome(self, s: str) -> str:

        def expand(l, r):
            while 0 <= l and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l + 1:r]

        res = s[0]

        for i in range(len(s)):
            res = max(res, expand(i, i), key=len)
            res = max(res, expand(i, i+1), key=len)

        return res


        