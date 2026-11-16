class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        n = len(nums)

        l = 0
        r = n - 1
        op_count = 0

        while l < r:
            if nums[l] == nums[r]:
                l += 1
                r -= 1
            elif nums[l] < nums[r]:
                nums[l + 1] += nums[l]
                l += 1
                op_count += 1
            else:
                nums[r - 1] += nums[r]
                r -= 1
                op_count += 1

        return op_count
