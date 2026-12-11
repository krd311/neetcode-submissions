class Solution:
    def dietPlanPerformance(self, calories: List[int], k: int, lower: int, upper: int) -> int:
        res = 0
        l = 0
        window = set()
        t = 0
        for r in range(len(calories)):
            t += calories[r]

            if r-l +1> k:
                t -= calories[l]
                l += 1
            if r - l + 1 == k:
                if t < lower:
                    res -= 1
                elif t > upper:
                    res += 1 

        return res
