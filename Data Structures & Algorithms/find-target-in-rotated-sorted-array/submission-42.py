class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0 , len(nums) - 1

        '''

        - [3,4,5,6,1,2] l = 0, m = 2, r = 5
        - [3,4,5,6,1,2] left side is sorted and target isn't in that interval, so search right side
        - [3,4,5,6,1,2] l = 3, mid = 4, r = 5
        - mid == target, return

        - [4, 5, 6, 7, 0, 1, 2] l = 0, m = 3, r = 6; target = 6
        - now searching [4, 5, 6] l = 0, m = 1, r = 2
        - 5 < target, so l = mid now 
        '''

        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            
            # check which side is sorted
            
            #in this case the left side is sorted
            if nums[l] <= nums[mid]:
                # check if target is in this range
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    # search other side of array
                    l = mid + 1
            elif nums[mid] < nums[r]:
                # check range and treat r like it can be a target
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
                    
        return -1   