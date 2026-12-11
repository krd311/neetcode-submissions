class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        nums.sort()
        nums.reverse()
        parts = [0] * k
        total = sum(nums)

        if total % k != 0:
            return False

        def checkParts(parts):
            return parts[0] == parts[-1]

        def backtrack(i, parts):
            if i >= len(nums):
                if checkParts(parts):
                    return True
                return

            visited = set()
            
            for x in range(len(parts)):
                if nums[i] + parts[x] <= (total / k) and i not in visited:
                    if nums[i] + parts[x] not in visited:
                        parts[x] += nums[i]
                        res = backtrack(i + 1, parts)
                        if res:
                            return True
                        parts[x] -= nums[i]
                        visited.add(nums[i] + parts[x])

            return False
            
        
        return backtrack(0, parts)
