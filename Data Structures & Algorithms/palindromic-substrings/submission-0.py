class Solution:
    def countSubstrings(self, s: str) -> int:

        res = 0

        def expand(l, r):
            nonlocal res
            while 0 <= l and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
                res += 1


        for i in range(len(s)):
            expand(i, i)
            res, expand(i, i+1)

        return res
        