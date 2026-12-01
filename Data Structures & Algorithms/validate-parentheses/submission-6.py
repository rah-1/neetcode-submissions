class Solution:
    def isValid(self, s: str) -> bool:

        stk = []

        for c in s:
            if c == "(" or c == "{" or c == "[":
                stk.append(c)
            elif c == ")" or c == "}" or c == "]":
                if stk:
                    if (c == ")" and stk[-1] == "(") or (c == "}" and stk[-1] == "{") or (c == "]" and stk[-1] == "["):
                        stk.pop()
                    else:
                        return False
                else:
                    return False


        if len(stk) == 0:
            return True
        
        return False
            
        