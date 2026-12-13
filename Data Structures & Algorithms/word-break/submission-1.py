class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        st = set(wordDict)
        mp = {}

        def dfs(i):
            if i == len(s):
                return True

            if i in mp:
                return mp[i]

            for j in range(i, len(s)):
                if s[i:j+1] in st:
                    if dfs(j+1):
                        mp[i] = True
                        return True

            mp[i] = False
            return False

        return dfs(0)
        