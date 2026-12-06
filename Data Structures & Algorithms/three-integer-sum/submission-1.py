class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        
        lst=[]
        for i in range(0,len(nums)):
                if i > 0 and nums[i] == nums[i - 1]:
                    continue 
                l=i+1
                r=len(nums)-1
                target=0
                while l<r:
                    sums=nums[i]+nums[r]+nums[l]
                    if sums>target:
                        r=r-1
                    elif sums<target:
                        l=l+1
                    else:
                        lst.append([nums[i],nums[l],nums[r]])
                        l=l+1
                        while l<r and nums[l]==nums[l-1]:
                            l=l+1
                    
        return lst
