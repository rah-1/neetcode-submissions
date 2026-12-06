class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # goal : l and r pointers, keep extending r until first dupe
        # after first dupe is detected, move l pointer until satisfied
        #

        if not s:
            return 0

        l = 0
        seen = set(s[l])
        maxlen = 1

        for r in range(1, len(s), 1):
            while s[r] in seen:
                    seen.remove(s[l])
                    l += 1
            maxlen = max(maxlen, r - l + 1)
            seen.add(s[r])

        return maxlen
        