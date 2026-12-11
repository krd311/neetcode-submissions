class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for arr in matrix:
            if arr[0] <= target <= arr[-1]:
                l, r = 0, len(arr) - 1
                while l <= r:
                    mid = l + ((r - l) // 2)
                    print(l,r,mid)
                    if arr[mid] == target:
                        return True
                    elif arr[mid] < target:
                        l = mid + 1
                    elif arr[mid] > target:
                        r = mid - 1

                    
        return False
