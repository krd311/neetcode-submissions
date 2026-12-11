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

        def checkRegions(regions):
            for region in regions:
                if not region or (region[0] == "0" and (len(region) > 1)) or not (0 <= int(region) <= 255):
                    return False
            return True

        def backtrack(dots, dotIndex):
            regions = [s[0: dots[0]],
                       s[dots[0]: dots[1]],
                       s[dots[1]: dots[2]],
                       s[dots[2]:]]
            # check if any region is not valid
            if dotIndex == 3:
                if checkRegions(regions):
                    ret.append(".".join(regions))
                return 

            for i in range(len(s)):
                dots[dotIndex] = i
                backtrack(dots, dotIndex + 1)

                
        backtrack([0,0,0], 0)

        return ret