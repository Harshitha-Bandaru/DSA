class Solution:
    def count_rotations(self, nums):
        # write your code here
        low, high = 0, len(nums)-1
        mini = nums[0]
        c = 0
        while(low<=high):
            mid=(low+high)//2
            if(nums[low]<=nums[high]):
                if(nums[low]<mini):
                    c = low
                    mini = nums[low]
                break
            if(nums[low]<=nums[mid]):
                if(nums[low]<mini):
                    c=low
                    mini = nums[low]
                low = mid+1
            else:
                if(nums[mid]<mini):
                    mini = nums[mid]
                    c=mid
                high = mid-1
        return c
        
