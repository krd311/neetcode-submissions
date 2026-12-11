class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # a + b + c = 0
        # b + c = -a
        '''
        sort nums
        loop through each element in nums via a for loop
        for each element we look at, conduct a two pointer search to see if two numbers add 
        up to -a

        '''

        nums.sort()
        ret = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            b, c = i + 1, len(nums) - 1

            while b < c:
                target = -nums[i]
                print(target, b ,c)
                if b >i + 1 and nums[b] == nums[b-1]:
                    b += 1
                    continue
                if nums[b] + nums[c] > target:
                    c -= 1
                elif nums[b] + nums[c] < target:
                    b += 1
                elif nums[b] + nums[c] == target:
                    ret.append([-target,nums[b],nums[c]])
                    b += 1

        return ret
            
        