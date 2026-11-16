class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        celling = 1 << 8
        x = 0
        for v in cells:
            x = (x << 1) + v

        x = (~(x ^ (x << 2)) & 0xFF) >> 2 << 1
        n = (n - 1) % 14

        for i in range(n):
            # print(x)
            x = (~(x ^ (x << 2)) & 0xFF) >> 2 << 1
            if x > celling:
                x -= celling
        
        result = [0] * 8
        for i in range(8):
            result[7 - i] = x & 1
            x >>= 1

        return result
