
# time: O(n), space: O(1)
class Solution:
    def minSwaps(self, data: list[int]) -> int:
        n = len(data)

        window_length = sum(data) # count of 1s

        if window_length == n:
            return 0
        
        l = 0
        r = window_length
        swap_count = 0

        for i in range(r):
            if data[i] == 0:
                swap_count += 1

        min_swap_count = swap_count

        while r < n:
            if data[r] == 0:
                swap_count += 1

            if data[l] == 0:
                swap_count -= 1

            min_swap_count = min(min_swap_count, swap_count)
            r += 1
            l += 1

        return min_swap_count
