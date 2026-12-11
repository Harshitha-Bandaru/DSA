class Solution:
    def findMin(self, nums: list[int]) -> int:
        low, high = 0, len(nums)-1
        mini = nums[0]
        while(low<=high):
            mid=(low+high)//2
            if(nums[low]<nums[high]):
                mini = min(nums[low],mini)
                break
            if(nums[low]==nums[mid]==nums[high]):
                mini = min(nums[low],mini)
                low+=1
                high-=1
                continue
            if(nums[low]<=nums[mid]):
                mini = min(nums[low],mini)
                low = mid+1
            else:
                mini = min(nums[mid],mini)
                high = mid-1
        return mini

        
