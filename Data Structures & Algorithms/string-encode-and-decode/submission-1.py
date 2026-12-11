class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += "#"
            res += str(len(s))
            res += "#"
            res += s
        return res


    def decode(self, s: str) -> List[str]:
        res = []

        i = 0
        print(s)

        while i < len(s):
            print(i)
            num = ""
            if s[i] == "#":
                i += 1
                while s[i] != "#":
                    num += s[i]
                    i += 1
                lenOfWord = int(num)
                # now i == #

                i += 1
                # now at first letter of word     
                res.append(s[i: i + lenOfWord])
                i = i + lenOfWord
        return res           