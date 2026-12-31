class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        sum=0
        maxi= float('-inf')
        for num in nums:
            sum+=num
            if sum>maxi:
                maxi=sum
            if sum<0:
                sum=0
        return maxi