class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        operators = ["+", "-", "*", "/"]
        
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                stack.append(tokens[i])
            elif tokens[i] in operators:
                firstNum = int(stack[-1])
                stack.pop()
                secondNum = int(stack[-1])
                stack.pop()

                if tokens[i] == "+":
                    stack.append(str(firstNum + secondNum))
                elif tokens[i] == "-":
                    stack.append(str(secondNum - firstNum))
                elif tokens[i] == "*":
                    stack.append(str(firstNum * secondNum))
                elif tokens[i] == "/":
                    stack.append(str(int(secondNum / firstNum)))
                
            if i == len(tokens)-1:
                return int(stack[-1])
                
        
        