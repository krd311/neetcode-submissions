class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ret = []

        def backtrack(i, soFar):
            if sum(soFar) == target:
                ret.append(soFar[::])
                return
            if i == len(candidates):
                return
            if sum(soFar) > target:
                return

            soFar.append(candidates[i])
            backtrack(i + 1, soFar)
            soFar.pop()

            curr = candidates[i]
            while i < len(candidates) and candidates[i] == curr:
                i += 1
            backtrack(i, soFar)

        backtrack(0, [])

        return ret