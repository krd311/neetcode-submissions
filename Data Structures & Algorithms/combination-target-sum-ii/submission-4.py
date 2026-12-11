class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ret = []

        def backtrack(i, path, tot):
            if tot > target:
                return
            if tot == target:
                ret.append(path[::])
                return
            if i >= len(candidates):
                return

            path.append(candidates[i])
            backtrack(i + 1, path, tot + candidates[i])
            path.pop()

            # find next different ele
            n = i
            while n < len(candidates) and candidates[n] == candidates[i]:
                n += 1

            backtrack(n, path, tot)

        backtrack(0, [], 0)

        return ret