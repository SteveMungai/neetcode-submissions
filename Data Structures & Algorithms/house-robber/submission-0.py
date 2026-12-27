class Solution:
    def rob(self, nums: List[int]) -> int:
        #tabulation/bottom-up
        n=len(nums)
        #dp array to store maximum loot
        dp=[0]*(n+1)
        #base case
        dp[0]=0
        dp[1]=nums[0]
        #Fill the dp array using tabulation
        for i in range(2,n+1):
           dp[i]=max(nums[i-1]+dp[i-2],dp[i-1])
        return dp[n]

        