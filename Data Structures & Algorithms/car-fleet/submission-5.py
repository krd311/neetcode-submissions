class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        - cars on one lane
        - pos -> loc
        - speed -> speed of car 
        

        - use a stack to maintain cars that are less than or equal to its next largest val
        - 
        '''

        stack = []

        cars = sorted(zip(position, speed))
        cars.reverse()
        # [(0, 1), (3, 3), (5, 1), (8, 4), (10, 2)]

        timeToReach = [0] * len(speed)
        for i in range(len(cars)):
            timeToReach[i] = (target - cars[i][0]) / cars[i][1]
        
        
        #print(timeToReach)
        
        # if a car has a smaller finish time than top of stack, it joins the pack
        #print(cars)
        stack.append(timeToReach[0])
        for i in range(1, len(timeToReach)):
            if stack and timeToReach[i] > stack[-1]:
                stack.append(timeToReach[i])
            

        return len(stack)
