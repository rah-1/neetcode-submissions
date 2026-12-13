class Solution:
    def numDecodings(self, s: str) -> int:

        mp = defaultdict(int)

        def dfs(i, re):

            if i in mp:
                return mp[i]

            if i == len(s):
                return 1

            if s[i] == "0":
                return 0

            if i < len(s):
                mp[i] += dfs(i+1, re[1:])

            if i + 1 < len(s) and int(s[i:i+2]) <= 26:
                mp[i] += dfs(i+2, re[2:])

            return mp[i]

        return dfs(0, s)