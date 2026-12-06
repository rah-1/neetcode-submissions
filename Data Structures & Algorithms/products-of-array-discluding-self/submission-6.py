class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zerocount = 0
        zeroidx = -1
        totalproduct = 1
        for i, n in enumerate(nums):
            if n == 0:
                zerocount += 1
                zeroidx = i
            else:
                totalproduct *= n
        if zerocount > 1:
            return [0] * len(nums)

        res = nums[:]
        if zerocount == 1:
            res = [0] * len(nums)
            res[zeroidx] = totalproduct
        else:
            res = [totalproduct // n for n in res]
        return res
        