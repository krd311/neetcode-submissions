class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ret = 0

        l, r = 0, 1

        while r < len(prices):
            print(ret, l ,r)
            ret = max(ret, prices[r] - prices[l])
            if prices[r] < prices[l]:
                l = r

            r += 1
        return ret
