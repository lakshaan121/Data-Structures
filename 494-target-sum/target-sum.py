
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = {}

        def f(i, sum1):
            if i >= n:
                return 1 if sum1 == target else 0

            if (i, sum1) in dp:
                return dp[(i, sum1)]

            pos = f(i + 1, sum1 + nums[i])
            neg = f(i + 1, sum1 - nums[i])

            dp[(i, sum1)] = pos + neg
            return dp[(i, sum1)]

        return f(0, 0)
