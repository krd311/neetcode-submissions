class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        '''
        greatest element among the elements to its right -> right only
        replace last with -1
        '''


        idx = len(arr) - 2
        # loop backward. if we come across an ele lt arr[i], arr[ele] = arr[i]

        curr = arr[len(arr) - 1]
        while idx >= 0:
            old = arr[idx]
            arr[idx] = curr
            curr = max(old, curr)
            idx -= 1
        arr[-1] = -1
        return arr