from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len (t):
            return False
        sc, st = defaultdict(int), defaultdict(int)

        for i in range(len(s)):
            sc[s[i]] += 1
            st[t[i]] += 1
        
        return sc == st
        
        