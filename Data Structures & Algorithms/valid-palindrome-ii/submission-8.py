class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def isPalindrome(s: str) -> bool:
            l, r = 0 , len(s)

            fixed = ""

            for c in s:
                if c.isalnum():
                    fixed += c.lower()

            s = fixed
            # len 2: 2 // 2 == 1 l = mid - 1, r = mid
            if len(s) % 2 == 1:
                l, r = len(s) // 2, len(s) // 2
            else:
                l, r = (len(s) // 2) - 1, len(s) // 2

            while l >= 0 and r <= len(s):
                if s[l] != s[r]:
                    return False
                
                l -= 1
                r += 1

            return True

        if isPalindrome(s):
            return True
        for i in range(1, len(s) + 1):

            excl = s[:i- 1] + s[i:]
            print(excl)
            if isPalindrome(excl):
                return True
        return False