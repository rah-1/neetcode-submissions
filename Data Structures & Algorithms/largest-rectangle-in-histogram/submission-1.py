class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        area = float('-inf')
        stk = []

        for index, height in enumerate(heights):
            start = index
            while stk and stk[-1][1] > height:
                i, h = stk.pop()
                area = max(area, (index - i) * h)
                start = i
            stk.append((start, height))

        
        for i, h in stk:
            area = max(area, (len(heights) - i) * h)

        return area

        