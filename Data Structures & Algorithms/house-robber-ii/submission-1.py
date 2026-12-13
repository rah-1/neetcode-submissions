class Solution:
    def rob(self, nums: List[int]) -> int:

        def help(nums: List[int]) -> int:

            if not nums:
                return 0
            if len(nums) == 1:
                return nums[0]

            dp = [0] * len(nums)
            # dp[i] = most money up through house i
            # dp[i] = max(dp[i-1], nums[i] + dp[i-2])
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])

            for i in range(2, len(nums)):
                dp[i] = max(dp[i-1], nums[i] + dp[i-2])

            return dp[-1]

        if len(nums) == 1:
            return nums[0]
        return max(help(nums[1:]), help(nums[:-1]))