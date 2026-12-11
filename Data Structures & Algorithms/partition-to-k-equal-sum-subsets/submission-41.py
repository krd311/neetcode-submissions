class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        nums.sort()
        states = [0] * k
        total = sum(nums)

        if sum(nums) % k != 0:
            return False

        def backtrack(i):
            if i >= len(nums):
                so = sorted(states)
                if so[0] == so[-1] and so[0] != 0 and so[-1] != 0:    
                    return True
                return
            
            for s in range(len(states)):
                if states[s] + nums[i] > total / k or (s > 0 and states[s - 1] == states[s]):
                    continue
                states[s] += nums[i]
                res = backtrack(i + 1)
                if res:
                    return True
                states[s] -= nums[i]
            return False

        return backtrack(0)
