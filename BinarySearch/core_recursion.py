class Solution:
    def search(self, nums: list[int], target: int) -> int:
        return self.binary_search(nums,0,len(nums)-1,target)

    def binary_search(self,nums:list[int], low:int, high:int, target:int)->int:
        if(low>high):
            return -1
        mid=(low+high)//2
        if(target==nums[mid]):
            return mid
        elif(target<nums[mid]):
            return self.binary_search(nums,low,mid-1,target)
        else:
            return self.binary_search(nums,mid+1,high,target)
    
    

        
