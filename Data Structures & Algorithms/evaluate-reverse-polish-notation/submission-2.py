class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operands = {"*", "/", "+", "-"}
        stk = []

        for t in tokens:
            if t in operands:
                second = stk.pop()
                first = stk.pop()
                res = 0
                if t == "+":
                    res = first + second
                if t == "-":
                    res = first - second
                if t == "*":
                    res = first * second
                if t == "/":
                    res = int(first / second)
                stk.append(res)
            else:
                stk.append(int(t))

        return stk[-1]


        