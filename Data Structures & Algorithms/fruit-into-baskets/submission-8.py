class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l = 0

        counts = defaultdict(int)
        window = set()
        ret = 0
        for r in range(len(fruits)):
            counts[fruits[r]] += 1
            while len(counts) > 2:
                counts[fruits[l]] -= 1
                if counts[fruits[l]] == 0:
                    del counts[fruits[l]]
                l += 1
            if len(counts) == 1:
                top = sorted(counts.values(), reverse=True)
                ret = max(ret, top[0])
            if len(counts) == 2:
                top = sorted(counts.values(), reverse=True)
                ret = max(ret, top[0]+ top[1])
        return ret
