class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s:
            return ""

        need = defaultdict(int)
        have = defaultdict(int)

        for c in t:
            need[c] += 1

        needct = len(need)
        havect = 0
        
        l = 0

        res = ""

        for r in range(len(s)):
            # check for met
            have[s[r]] += 1
            if have[s[r]] == need[s[r]]:
                havect += 1
            while havect == needct:
                if res == "":
                    res = s[l:r+1]
                res = min(res, s[l:r+1], key=len)
                have[s[l]] -= 1
                if have[s[l]] < need[s[l]]:
                    havect -= 1
                l += 1

        return res


        
        