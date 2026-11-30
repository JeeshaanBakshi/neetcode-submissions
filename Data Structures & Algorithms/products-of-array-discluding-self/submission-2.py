class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro=1
        pror=1
        left=[1]
        right=[1]
        for i in range(1,len(nums)):
            pro=pro*nums[i-1]
            left.append(pro)
            


        for i in range(len(nums), 1, -1):
            pror=pror*nums[i-1]
            right.append(pror)

        l=[]
        f=0
        result = []
        n = len(nums)
        for i in range(n):
                result.append(left[i] * right[n - 1 - i])
        return result
        