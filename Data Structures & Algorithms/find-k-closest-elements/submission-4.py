class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        ret = []

        def findInsertionPoint(arr, target):
            l, r = 0, len(arr)

            while l < r:
                mid = (l + r) // 2
                if arr[mid] == target:
                    return mid
                if arr[mid] < target:
                    l = mid + 1
                else:
                    r = mid

            return l

        '''
        - we need to see where x can be inserted 
        '''

        ins = findInsertionPoint(arr, x)

        r = ins 
        l = ins - 1

        if ins == len(arr):
            while len(ret) < k:
                ret.append(arr[l])
                l -= 1
            ret.sort()
            return ret

        print(ins)

        while l >= 0 and r < len(arr) and len(ret) < k:
            if abs(arr[l] - x) < abs(arr[r] - x) or (abs(arr[l] - x) == abs(arr[r] - x) and arr[l] < arr[r]):
                ret.append(arr[l])
                l -= 1
            elif abs(arr[l] - x) > abs(arr[r] - x) or (abs(arr[l] - x) == abs(arr[r] - x) and arr[l] > arr[r]):
                ret.append(arr[r])
                r += 1
            else:
                ret.append(arr[l])
                l -= 1


        while l >= 0 and len(ret) < k:
            if len(ret) == k:
                break
            ret.append(arr[l])
            l -= 1
            

        while r < len(arr) and len(ret) < k:
            ret.append(arr[r])
            r += 1


        ret.sort()
        return ret

            