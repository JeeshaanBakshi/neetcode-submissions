class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left, right = [1], [1]
        for i in range(1, n):
            left.append(left[-1] * nums[i - 1])
            right.append(right[-1] * nums[n - i])
        return [left[i] * right[n - 1 - i] for i in range(n)]