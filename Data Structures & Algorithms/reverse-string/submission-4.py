class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        
        curr = 0
        read = len(s) - 1

        while curr != read and (curr < read):
            print(curr,read)
            temp = s[curr]
            s[curr] = s[read]
            s[read] = temp
            print(s)
            curr += 1
            read -= 1