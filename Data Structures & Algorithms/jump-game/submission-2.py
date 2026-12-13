class Solution:
    def canJump(self, nums: List[int]) -> bool:
        seen = set()
        res = False

        def dfs(idx):
            nonlocal res
            if idx >= len(nums) or idx < 0:
                return

            if idx == len(nums) - 1:
                res = True

            seen.add(idx)

            for n in range(nums[idx] + 1):
                if idx + n not in seen:
                    dfs(idx + n)
                if idx - n not in seen:
                    dfs(idx - n)

        dfs(0)
        return res        