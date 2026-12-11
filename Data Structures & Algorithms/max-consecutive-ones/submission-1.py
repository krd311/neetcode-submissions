class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        total = 0
        running = 0
        for val in nums:
            if val == 1:
                running += 1
                print(running)
            else:
                total = max(running, total)
                running = 0
        total = max(running, total)
        return total