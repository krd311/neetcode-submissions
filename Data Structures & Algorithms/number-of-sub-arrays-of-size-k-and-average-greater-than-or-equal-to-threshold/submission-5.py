class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        windowSum = 0
        l = 0
        ret = 0
        for r in range(len(arr)):
            if r - l  + 1> k:
                windowSum -= arr[l]
                l += 1

            windowSum += arr[r]

            if windowSum / k >= threshold and r - l + 1 == k:
                ret += 1
        return ret
