class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)

        if n == 1:
            return nums[0]

        def rob_linear(nums):
            n = len(nums)

            dp = [0] * (n + 1)

            dp[0] = 0
            dp[1] = nums[0]

            for i in range(2, n + 1):
                dp[i] = max(
                    nums[i-1] + dp[i-2],
                    dp[i-1]
                )

            return dp[n]

        # Case 1: Exclude the last house
        case1 = rob_linear(nums[:-1])

        # Case 2: Exclude the first house
        case2 = rob_linear(nums[1:])

        return max(case1, case2)