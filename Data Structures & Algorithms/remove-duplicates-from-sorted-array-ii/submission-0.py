class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 2
        count = 0
        for r in range(2, len(nums)):
            # this says, if we find a unique val, put it at our write pointer
            # but in this new version, we can have the value next to our write pointer be the same as the val at pointer
            if nums[r] != nums[l - 2]:
                nums[l] = nums[r]
                l += 1
        return l