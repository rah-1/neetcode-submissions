class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        ll = defaultdict(int)
        mx = 0

        if len(s) == 0:
            return 0
        
        if len(s) == 1:
            return 1

        l, r = 0, 0

        while r < len(s):
            curr = s[r]
            if ll[curr] == 0:
                ll[curr] += 1
                r += 1
                mx = max(mx, r - l)
            else:
                while l < r and ll[curr] != 0:
                    ll[s[l]] -= 1
                    l += 1
            

        return mx

        