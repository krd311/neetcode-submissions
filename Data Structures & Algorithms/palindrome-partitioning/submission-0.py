class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ret = []

        def isPalindrome(s):
            mid = len(s)// 2

            # aaaa
            # mid = 0 + 3 // 2 == 1

            if len(s) % 2 == 1:
                l, r = mid, mid
            else:
                l, r = mid - 1, mid

            while l >=0 and r < len(s):
                if s[l] != s[r]:
                    return False
                
                l -= 1
                r += 1
            return True

        def backtrack(i,soFar, col):
            '''
            - we can split the string at i or i + 1, but only if when we split it it is a palindome
            '''
            print(soFar)

            if i >= len(s):
                ret.append(col[::])
                return

            

            for j in range(i, len(s)):
                if isPalindrome(s[i:j + 1]):
                    soFar += s[j]
                    col.append(s[i:j + 1])
                    backtrack(j + 1,soFar, col)
                    col.pop()
                    soFar = soFar[:-1]
            return 

        backtrack(0, "", [])

        return ret