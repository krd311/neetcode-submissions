class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            # compare left and right
            # if left is greater than right, min is on left side
            # update mid and ptrs as necessary

            mid = (l + r) // 2

            if nums[r] < nums[mid]:
                # rotation is in this interval
                l = mid + 1
            elif nums[r] >= nums[mid]:
                r = mid 
        return nums[l]
