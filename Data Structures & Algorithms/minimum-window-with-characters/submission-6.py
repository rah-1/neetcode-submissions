class Solution:
    def minWindow(self, s: str, t: str) -> str:

        need_ct = len(set(t))
        have_ct = 0

        need = defaultdict(int)
        have = defaultdict(int)

        res = ""

        if len(s) < len(t):
            return ""

        for c in t:
            need[c] += 1

        
        l = 0
        
        for r in range(len(s)):
            have[s[r]] += 1
            if have[s[r]] == need[s[r]]:
                have_ct += 1
            if need_ct == have_ct:
                if res == "":
                    res = s[l:r+1]
                res = min(res, s[l:r+1], key=len)

                while l < r and need_ct == have_ct:
                    l += 1
                    have[s[l - 1]] -= 1

                    if have[s[l - 1]] < need[s[l - 1]]:
                        have_ct -= 1
                    else:
                        res = min(res, s[l:r+1], key=len)
                    

        return res


        