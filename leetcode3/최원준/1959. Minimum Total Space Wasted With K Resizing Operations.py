from functools import cache

class Solution:
    def minSpaceWastedKResizing(self, nums: list[int], k: int) -> int:
        n = len(nums)

        @cache
        def dp(i, remain):
            if i == n:
                return 0

            if remain == 0:
                return float('inf')

            max_val = 0
            total = 0
            result = float('inf')

            for j in range(i, n):
                max_val = max(max_val, nums[j])
                total += nums[j]

                waste = max_val * (j - i + 1) - total

                result = min(
                    result,
                    waste + dp(j + 1, remain - 1)
                )

            return result

        return dp(0, k + 1)
