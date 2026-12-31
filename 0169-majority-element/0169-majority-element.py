class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt=0
        for num in nums:
            if cnt==0:
                cnt=1
                el=num
            elif num == el:
                cnt+=1
            else :
                cnt-=1
        return el