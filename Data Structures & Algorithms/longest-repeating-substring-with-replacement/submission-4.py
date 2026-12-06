class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        counts = defaultdict(int)
        maxf = 1

        # algo == valid window when maxf + k >= l - r

        res = 1
        l = 0
        counts[s[l]] += 1

        for r in range(1, len(s)):
            counts[s[r]] += 1
            maxf = max(maxf, counts[s[r]])

            while r - l + 1 > maxf + k: # invalid condition
                counts[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)

        return res


        