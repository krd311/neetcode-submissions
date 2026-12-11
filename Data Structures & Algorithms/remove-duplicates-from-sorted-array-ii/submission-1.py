class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 2

        '''
        - start at index 2 because the first two are for sure valid
        - if r is equal to nums[r - 2] then we cant include r
        '''

        for r in range(2, len(nums)):
            print(nums[r], nums[r-2])
            if nums[r] != nums[l - 2]:
                nums[l] = nums[r]
                l += 1
        return l