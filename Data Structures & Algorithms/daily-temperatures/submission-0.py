class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # res[i] == number of days after ith day before a warmer temp appears
        '''
        •	** greater question → usually use a decreasing stack **
	    •	smaller question → usually use an increasing stack
        '''
        res = [0] * len(temperatures)
        stack = [0]

        for i in range(1,len(temperatures)):
            # once we get to an element, if this element breaks the pattern,
            # pop elements until order is restored
            # where/ how do we handle res??

            while stack and temperatures[stack[-1]] < temperatures[i]:
                res[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        return res
            
