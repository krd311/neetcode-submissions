class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        ops = {"+", "-", "*", "/"}
        for token in tokens:
            stack.append(token)

            if token in ops:
                op = stack.pop()
                second = int(stack.pop())
                first = int(stack.pop())

                if token == "+":
                    stack.append(first + second)
                elif token == "-":
                    stack.append(first - second)
                elif token == "*":
                    stack.append(first * second)
                elif token == "/":
                    stack.append(int(first / second))
        return int(stack[-1])
                
