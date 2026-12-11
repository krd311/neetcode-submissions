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
        # total: the total of the elements in currentList
        def backtrack(i, currentList, total):

            # if this total is equal to target, add it to res and backtrack
            # to find more candidates
            if total == target:
                res.append(currentList[::])
                return

            # backtrack if the total is not viable
            if total > target:
                return

            # check the elements after this one
            # if adding element i would make sum > total,
            # no point, just stop the loop
            for j in range(i, len(nums)):
                if total + nums[j] > target:
                    return
                # try the algo with element j
                currentList.append(nums[j])
                backtrack(j, currentList, total + nums[j])
                # then try without it to see what happens
                currentList.pop()
                


        backtrack(0, [], 0)

        return res