class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        have = defaultdict(int)
        need = defaultdict(int)
        for c in s1:
            need[c] += 1  # changed

        l = 0
        r = len(s1)

        for x in range(len(s1)):
            if x < len(s2):
                have[s2[x]] += 1  # changed

        while r < len(s2):
            if have == need:
                return True
            have[s2[l]] -= 1
            if have[s2[l]] == 0:  # added
                del have[s2[l]]
            have[s2[r]] += 1
            l+=1
            r+=1

        return have == need  # changed