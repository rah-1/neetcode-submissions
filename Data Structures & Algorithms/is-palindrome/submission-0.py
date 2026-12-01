class Solution:
    def isPalindrome(self, s: str) -> bool:

        low = 0
        hi = len(s) - 1

        while (low < hi):
            if not s[low].isalnum():
                low += 1
                continue
            if not s[hi].isalnum():
                hi -= 1
                continue
            if s[low].lower() != s[hi].lower():
                return False
            low += 1
            hi -= 1
        

        return True
                

        