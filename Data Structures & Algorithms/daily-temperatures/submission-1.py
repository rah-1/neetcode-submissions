class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        res = [0] * len(temperatures)
        stk = []

        for day, temp in enumerate(temperatures):
            while stk and temp > stk[-1][1]:
                popped = stk.pop()
                res[popped[0]] = day - popped[0]
            stk.append((day, temp))

        return res
        