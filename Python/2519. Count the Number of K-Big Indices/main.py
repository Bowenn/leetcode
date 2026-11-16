import heapq

# time: O(nlogk), space: O(n)
class Solution:
    def kBigIndices(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if k == 0:
            return n
        if k > n // 2 + 1:
            return 0

        is_k_big = [False for _ in range(n)]

        count = 0

        # 1. check from left to right
        left_heap = nums[0:k]
        heapq.heapify_max(left_heap)

        for i in range(k, n):
            if nums[i] > left_heap[0]:
                is_k_big[i] = True
            elif nums[i] < left_heap[0]:
                heapq.heapreplace_max(left_heap, nums[i])

        # 2. check from right to left
        right_heap = nums[n - k:n]
        heapq.heapify_max(right_heap)

        for i in range(n - k - 1, -1, -1):
            if nums[i] > right_heap[0]:
                if is_k_big[i]:
                    count += 1
            elif nums[i] < right_heap[0]:
                heapq.heapreplace_max(right_heap, nums[i])

        return count
