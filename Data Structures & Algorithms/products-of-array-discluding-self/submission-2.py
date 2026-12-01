class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        zero_ct = 0
        zero_idx = -1
        total = 1
        for i, n in enumerate(nums):
            total *= n
            if n == 0:
                zero_ct += 1
                zero_idx = i
        
        if zero_ct > 1:
            return [0] * len(nums)

        if zero_ct == 1:
            total = 1
            for i, n in enumerate(nums):
                if i != zero_idx:
                    total *= n


        ret = []
        for i, n in enumerate(nums):
            if zero_ct == 0:
                ret.append(int(total / n))
            else:
                if i != zero_idx:
                    ret.append(0)
                else:
                    ret.append(total)

        return ret
        