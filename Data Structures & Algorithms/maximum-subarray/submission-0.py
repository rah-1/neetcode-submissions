class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        l = 0
        total = nums[l]
        res = total

        for r in range(1, len(nums)):
            if total < 0:
                total = 0
                l = r
            total += nums[r]
            res = max(res, total)

        return res




        