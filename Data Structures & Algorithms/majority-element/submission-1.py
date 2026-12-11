class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        nums.sort()
        ct = 1
        for i in range(1, len(nums)):
            if nums[i - 1] != nums[i]:
                ct = 1
            else:
                ct += 1
                if ct > (len(nums)/2):
                    return nums[i]