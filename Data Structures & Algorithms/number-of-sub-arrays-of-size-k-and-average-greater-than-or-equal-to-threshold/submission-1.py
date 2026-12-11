class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        window = []
        l = 0
        ret = 0
        for r in range(len(arr)):
            if r - l  + 1> k:
                window.remove(arr[l])
                l += 1

            window.append(arr[r])

            if sum(window) / k >= threshold and len(window) == k:
                ret += 1
        return ret
