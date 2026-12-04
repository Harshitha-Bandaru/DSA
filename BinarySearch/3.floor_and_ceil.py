class Solution:
    def getFloorAndCeil(self, nums, x):
        low=0
        high=len(nums)-1
        ans=high+1
        while(low<=high):
            mid=(low+high)//2
            if(nums[mid]>=x):
                ans=mid
                high=mid-1

            else:
                low=mid+1
        if ans < len(nums) and nums[ans] == x:
            return x, x
        floor = nums[ans-1] if ans>0 else -1
        ceil = nums[ans] if ans<len(nums) else -1
        return floor, ceil
       
