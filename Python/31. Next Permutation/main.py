class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        n = len(nums)
        i = n - 1
        while i > 0 and nums[i - 1] >= nums[i]:
            i -= 1
        
        if i == 0: # reverse all
            for k in range(n // 2):
                nums[k], nums[n - 1 - k] = nums[n - 1 - k], nums[k]
            return
        
        j = i
        i -= 1
        while j < n and nums[j] > nums[i]:
            j += 1
        
        j -= 1

        nums[i], nums[j] = nums[j], nums[i]

        # reverse tailing decreasing part
        for k in range((n - i - 1) // 2):
            nums[i + 1 + k], nums[n - 1 - k] = nums[n - 1 - k], nums[i + 1 + k]
        return
