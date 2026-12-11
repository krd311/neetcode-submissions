class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            rightmost = n & 1
            res = res << 1
            res = rightmost | res
            n = n >> 1

        return res