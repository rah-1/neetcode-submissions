class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        # (target - position) / speed = time

        cars = sorted(zip(position, speed))
        # cars = [(pos, speed), ...]
        stk = []

        for i in range(len(cars) - 1, -1, -1):
            curr_pos = cars[i][0]
            curr_speed = cars[i][1]
            time = (target - curr_pos) / curr_speed
            if not stk or time > stk[-1]:
                stk.append(time)

        return len(stk)




        