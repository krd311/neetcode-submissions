class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = defaultdict(int)

        # target = nums[x] + ?
        # num[x] = ? - target
        # ? = target - nums[x]

        for i in range(len(nums)):
            print(nums[i])
            if target - nums[i] in d:
                return [d[target- nums[i]], i]
            else:
                d[nums[i]] = i