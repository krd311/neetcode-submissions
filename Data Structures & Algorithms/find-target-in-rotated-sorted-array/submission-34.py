class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
    
        if nums[l] == target:
            return l
        if nums[r] == target:
            return r
        while l <= r:
            mid = (l + r) //2
            print(mid, l, r)
            if nums[mid] == target:
                return mid
            if nums[r] <= nums[mid]:
                if nums[l] <= target <= nums[mid]:
                    # if the left side is the sorted side
                    # and if target is on this sorted side
                    r = mid  - 1
                else:
                    # if it is on the unsorted side, check that side
                    l = mid + 1
                    
            else:
                # if the right side is the sorted side
                if nums[mid] <= target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
        