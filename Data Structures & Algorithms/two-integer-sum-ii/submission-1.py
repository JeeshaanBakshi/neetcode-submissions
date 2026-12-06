class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
                l,r=0,len(nums)-1
                while l<r:
                    sum=nums[r]+nums[l] 
                    if sum>target:
                        r=r-1
                    elif sum<target:
                        l=l+1
                    else:
                        return [l+1,r+1]
                
