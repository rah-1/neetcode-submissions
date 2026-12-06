class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        res = -1
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                res = m
                break

            if nums[m] >= nums[l]: # sorted side
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else: # unsorted side
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1

        return res