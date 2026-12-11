class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
    
        if nums[l] == target:
            return l
        if nums[r] == target:
            return r
        while l <= r:
            mid = (l + r) //2

            if nums[mid] == target:
                return mid
            print(mid, l , r)
            # left side is sorted
            if nums[l] <= nums[mid]:
                # if the target is in this range
                if nums[l] <= target <= nums[mid]:
                    r = mid - 1
                # if it is not in this range
                else:
                    l = mid + 1
            else:
                # if the target is on the mid -> right side
                if nums[mid] <= target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
        