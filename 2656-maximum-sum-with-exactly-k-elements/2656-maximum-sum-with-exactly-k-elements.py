class Solution:
    def maximizeSum(self, nums, k):
        max_num = max(nums)
        return k * max_num + (k * (k - 1)) // 2