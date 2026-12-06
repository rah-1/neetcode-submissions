class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        need = defaultdict(int)
        for c in t:
            need[c] += 1

        have = defaultdict(int)

        have_ct = 0
        need_ct = len(set(t))

        l = 0
        res = ""

        for r in range(len(s)):
            have[s[r]] += 1
            if have[s[r]] == need[s[r]]:
                have_ct += 1
            while have_ct == need_ct:
                if res == "":
                    res = s[l:r+1]
                res = min(res, s[l:r+1], key=len)
                have[s[l]] -= 1
                if have[s[l]] < need[s[l]]:
                    have_ct -= 1
                l += 1


        return res
        

        
        