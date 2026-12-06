class Solution:
    def isValid(self, s: str) -> bool:

        stk = []
        opn = {"{", "(", "["}
        pairs = {"}" : "{", ")" : "(", "]": "["}

        for c in s:
            if c in opn:
                stk.append(c)
            else:
                if stk and pairs[c] == stk[-1]:
                    stk.pop()
                else:
                    return False

        return len(stk) == 0

        