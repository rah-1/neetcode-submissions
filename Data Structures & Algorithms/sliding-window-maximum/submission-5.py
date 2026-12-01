class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        l = 0
        r = 0

        q = deque()
        # (pos, val)

        res = []

        for r in range(len(nums)):
            while q and q[-1][1] <= nums[r]:
                q.pop()

            while q and q[0][0] < l:
                q.popleft()

            q.append((r, nums[r]))

            if r - l + 1 == k:
                l += 1
                res.append(q[0][1])



     
        return res
        