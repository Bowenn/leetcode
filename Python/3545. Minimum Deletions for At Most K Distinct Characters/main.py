
import heapq

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n = len(s)
        if k >= n or k >= 26:
            return 0
        
        BASE_CODE = ord('a')
        c_count_list: list[int] = [0 for _ in range(26)]

        for c in s:
            index = ord(c) - BASE_CODE
            c_count_list[index] -= 1
        
        heapq.heapify(c_count_list)

        # print(c_count_list)
        for i in range(k):
            n += heapq.heappop(c_count_list)
        
        return n
