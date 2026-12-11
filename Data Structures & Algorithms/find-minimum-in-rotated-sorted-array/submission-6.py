class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        l, r = 0, len(nums) - 1
        res = float('inf')
        while l < r:

            # if the number at l is less than the number at r, then the array is sorted.
            # if not, then there is a pivot point between the two indexes. 
            # compare to mid?

            mid = (r + l) // 2
            res = min(res, nums[mid])

            print(l,mid,r)

            # we are are not in a sorted section
            if nums[l] > nums[r]:
                # break down and find the sorted section within here
                if nums[l] > nums[mid]:
                    r = mid
                elif nums[l] < nums[mid]:
                    l = mid + 1
                else:
                    return min(nums[l], nums[r])
            else:
                # if l < r, then we need to see which side is not sorted?
                res = min(res, nums[l])
                break
        res = min(res,nums[l])
        return res