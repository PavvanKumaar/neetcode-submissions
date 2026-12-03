class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1]*len(nums)
        if len(nums) == 1:
            return 1
        dp[0] = 1
        for i in range(1,len(nums)):
            maxi = -float('inf')
            for j in range(i):
                if nums[j]<nums[i]:
                    maxi = max(maxi,dp[j])
                    dp[i] = 1+maxi
        return max(dp)