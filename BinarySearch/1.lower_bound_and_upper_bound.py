# In a sorted array, the lower bound of a target value `x` is the smallest index whose element is greater than or equal to `x` (or the length of the array if no such element exists).
class Solution:
    def lowerBound(self, nums, x):
        low = 0
        high = len(nums)-1
        ans = high+1
        while(low<=high):
            mid=(low+high)//2
            if(nums[mid]>=x):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans

# In a sorted array, the upper bound of a target value `x` is the smallest index whose element is greater than `x` (or the length of the array if no such element exists).
class Solution:
    def upperBound(self, nums, x):
        low = 0
        high = len(nums)-1
        ans = high+1
        while(low<=high):
            mid=(low+high)//2
            if(nums[mid]>x):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans

       




       


