class Solution:
    def isPalindrome(self, s: str) -> bool:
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

        print(l,r)

        while l >= 0 and r <= len(s):
            if s[l] != s[r]:
                print(s[l] == s[r])
                return False
            
            l -= 1
            r += 1

        return True
