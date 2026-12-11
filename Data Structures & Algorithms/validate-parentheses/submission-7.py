class Solution:
    def isValid(self, s: str) -> bool:
        #brackets = {"}":"{", "]":"[", ")":"("}
        brackets = {"{":"}", "[":"]", "(":")"}

        stack = []
        for c in s:
            if c in brackets:
                stack.append(c)
            else:
                # come across closing bracket
                # we need to close what corresponds with top of stack 
                if not stack or brackets[stack[-1]] != c:
                    return False
                else:
                    stack.pop()
        return True if not stack else False 