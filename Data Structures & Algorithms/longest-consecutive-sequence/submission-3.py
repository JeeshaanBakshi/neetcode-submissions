class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) > 0:
            nums.sort()
            start = nums[0]
            d = {start: 1}
            for i in range(1, len(nums)):
                if nums[i-1] == nums[i]:
                    pass
                elif nums[i] != nums[i-1] + 1:
                    d[nums[i]] = 1
                    start = nums[i]
                else:
                    d[start] = d[start] + 1
            return max(d.values())
        else:
            return 0