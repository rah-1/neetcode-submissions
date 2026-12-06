class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        s = set(nums)
        longest = 0

        for num in s:
            if num-1 not in s:
                lgt = 1
                while num + lgt in s:
                    lgt += 1
                longest = max(longest, lgt)

        return longest

        
        