class Solution:
    def trap(self, height: List[int]) -> int:

        if not height:
            return 0

        water = 0

        l = 0
        r = len(height) - 1

        leftmax = height[l]
        rightmax = height[r]

        while (l < r):
            if leftmax < rightmax:
                water += min(leftmax, rightmax) - height[l]
                l += 1
                leftmax = max(leftmax, height[l])
            else:
                water += min(leftmax, rightmax) - height[r]
                r -= 1
                rightmax = max(rightmax, height[r])

        return water
        




        