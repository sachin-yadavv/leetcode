class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)
        j = -1
        cnt = 0

        for num in nums:
            if num == 0:
                j = cnt
                break
            cnt += 1

        if j == -1:
            return

        for k in range(j + 1, n):
            if nums[k] != 0:
                nums[k], nums[j] = nums[j], nums[k]
                j += 1