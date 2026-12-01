class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i, e in enumerate(nums):
            if e > 0:
                break
            if i > 0 and e == nums[i - 1]:
                continue
            
            l = i + 1
            r = len(nums) - 1

            while (l < r):
                tree = e + nums[l] + nums[r]

                if tree == 0:
                    res.append([e, nums[l], nums[r]])
                    r -= 1
                    l += 1
                    while (l < r) and nums[l] == nums[l-1]:
                        l += 1
                elif tree > 0:
                    r -= 1
                else:
                    l += 1

        return res
                


        
        