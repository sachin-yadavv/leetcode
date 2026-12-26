class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)

        if n == 0:
            return

        k %= n

        nums[0:n] = reversed(nums[0:n])
        nums[0:k] = reversed(nums[0:k])
        nums[k:n] = reversed(nums[k:n])