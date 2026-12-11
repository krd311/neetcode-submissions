class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # decision tree: include this element or not?
        # should we include a different element?
        # if including an element makes our sum higher than target, do not use it
        # if our sum equals the target, add our combinations to res

        nums.sort()

        res = []

        # i: index
        # currentList: the combination we current have
        # total: 
        def backtrack(i, currentList, total):
            if total == target:
                res.append(currentList[::])
                return
            if total > target:
                return

            for j in range(i, len(nums)):
                if total + nums[j] > target:
                    return
                currentList.append(nums[j])
                backtrack(j, currentList, total + nums[j])
                currentList.pop()
                


        backtrack(0, [], 0)

        return res