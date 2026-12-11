class Solution:
    def isValid(self, s: str) -> bool:
        #brackets = {"}":"{", "]":"[", ")":"("}
        brackets = {"{":"}", "[":"]", "(":")"}

        stack = []
        for c in s:
            print(c)
            if c in brackets:
                stack.append(brackets[c])
                
            else:
                # this means it's a closing bracket
                # if this isn't the right one, reuturn false
                if not stack or  stack[-1] != c:
                    return False 
                else:
                    stack.pop() 
        return len(stack) == 0

