class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def first_occurence(self,nums,target):
            first = -1
            low, high = 0, len(nums)-1
            while(low<=high):
                mid=(low+high)//2
                if(nums[mid]==target):
                    first=mid
                    high=mid-1
                if(nums[mid]<target):
                    low = mid+1
                if(nums[mid]>target):
                    high = mid-1
            return first
        def last_occurence(self,nums,target):
            last=-1
            low, high = 0, len(nums)-1
            while(low<=high):
                mid=(low+high)//2
                if(nums[mid]==target):
                    last=mid
                    low=mid+1
                if(nums[mid]<target):
                    low = mid+1
                if(nums[mid]>target):
                    high = mid-1
            return last
        return first_occurence(self,nums,target),last_occurence(self,nums,target)
        
            
