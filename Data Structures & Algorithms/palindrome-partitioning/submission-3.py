class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ret =[]

        def isPalindrome(s):
            # hell l, r = 1,2; mid = 4 // 2 == 2
            # hello l,r = 2
            if len(s) == 1:
                return True
            if len(s) == 2:
                return s[0] == s[1]
            mid = len(s) // 2
            if len(s) % 2 == 0:
                l, r = mid - 1, mid
            else:
                l, r = mid, mid

            while l >= 0 and r <= len(s):
                if s[l] != s[r]:
                    return False
                l -= 1
                r += 1
            
            return True

        def backtrack(i, path):
            if i >= len(s):
                if i == len(s):
                    ret.append(path[::])
                return

            for j in range(i, len(s)):
                if isPalindrome(s[i: j + 1]):
                    path.append(s[i: j + 1])
                    backtrack(j + 1, path)
                    path.pop()

        backtrack(0, [])

        return ret