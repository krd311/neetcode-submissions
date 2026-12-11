class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l = 0        
        coll = set()
        for r in range(len(nums)):
            if r - l > k:
                coll.remove(nums[l])
                l += 1
            
            if nums[r] in coll:
                return True
            coll.add(nums[r])

        return False