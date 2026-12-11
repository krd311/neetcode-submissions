class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = 0
        res = 0
        zeros = 0

        # loop through array
        # if we catch a zero, note it
        # once we come across another zero, shrink window while another zero is in window
        # return max size of window
        curr = 0
        for r in range(len(nums)):
            #print(l,r)
            if nums[r] == 0:
                zeros += 1

            while zeros > 1:
                if nums[l] == 0:
                    zeros -= 1
                l += 1

            res = max(res, r - l + 1)
                
                    
        return res