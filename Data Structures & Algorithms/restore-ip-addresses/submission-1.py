class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        ret = []

        '''
        - we can track the current IP addr we are building
        - 4 integers separated by single dots 4 states
        - given string of digits, return all valid IPs from inserting dots into s
        - no reordering
        - no leading 0s
        
        - place a dot here, or on the next index?
        - if not valid, return
        - 3 dots
        - we can place a dot down and look between curr dot and next

        - we place a dot down and see if we formed a valid region after doing so
        - if not, return

        '''

        def backtrack(i, dots, curr):
            # if we have looked at all characters, check if we have placed all dots
            if dots > 4:
                return
            if i >= len(s):
                if dots == 4:
                    ret.append(curr[:-1])
                return

            for j in range(i, min(len(s), i + 3)):
                region = s[i:j+ 1]
                if not region or (len(region) > 1 and region[0] == "0") or not (0 <= int(region) <= 255):
                    continue
                #print(j, dots, region)
                backtrack(j + 1, dots + 1, curr + region + ".")



        backtrack(0, 0, "")

        return ret