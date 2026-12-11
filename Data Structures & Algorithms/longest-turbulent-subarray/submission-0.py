class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        ret = 0
        l = 0
        windowLen = 0

        '''
        - two scenarios: need the next ele to be bigger or need next smaller
        - if we get a valid next ele (r) then counter += 1
        - if we dont, set l = r and continue again
        - issue is how do we enforce the policy
        '''
        currDirection = -1
        prevDir = 0

        if len(arr) == 1:
            return 1

        # current: -1 means prev is smaller, 1 curr smaller, 0 if even
        for r in range(1, len(arr)):
            curr = arr[r]
            prev = arr[r - 1]

            if prev < curr:
                currDirection = -1
            elif curr < prev:
                currDirection = 1
            elif curr == prev:
                currDirection = 0

            if currDirection == 0:
                l = r

            if prevDir == currDirection and (0,0) != (prevDir, currDirection):
                l = r - 1

            ret = max(ret, r - l + 1)

            prevDir = currDirection
                
        return ret
            
            
                

            