class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []

        def dfs(i, currlist, currsum):
            if currsum > target or i >= len(nums):
                return
            
            if currsum == target:
                res.append(currlist.copy())
                return

            currlist.append(nums[i])
            dfs(i, currlist, currsum + nums[i])
            currlist.pop()
            dfs(i + 1, currlist, currsum)


        dfs(0, [], 0)
        return res
        