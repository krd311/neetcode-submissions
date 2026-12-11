class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1Dict = dict()
        s2Dict = dict()

        for letter in s:
            if letter not in s1Dict:
                s1Dict[letter] = 1
            else:
                s1Dict[letter] += 1
        
        for letter in t:
            if letter not in s2Dict:
                s2Dict[letter] = 1
            else:
                s2Dict[letter] += 1
        
        return s1Dict == s2Dict