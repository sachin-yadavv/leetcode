class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        mid=0
        n= len(nums)
        high=n-1
        low=0
        while mid<=high:
            if nums[mid]==0:
                nums[low],nums[mid] = nums[mid] , nums[low]
                low+=1
                mid+=1           
            elif nums[mid]==1:
                mid+=1
            else :
                nums[mid],nums[high] = nums[high], nums[mid]
                high-=1
        

        