from collections import deque

class MinStack:

    def __init__(self):
        self.q = deque()
        self.s = []

    def push(self, val: int) -> None:
        self.s.append(val)
        if len(self.q) == 0 or val <= self.q[0]:
            self.q.appendleft(val)

    def pop(self) -> None:
        popped = self.s.pop()
        if self.q[0] == popped:
            self.q.popleft()

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.q[0]