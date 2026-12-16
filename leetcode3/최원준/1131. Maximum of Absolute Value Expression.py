class Solution:
    def maxAbsValExpr(self, arr1: list[int], arr2: list[int]) -> int:
        n = len(arr1)
        result = 0

        for x, y in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            min_val = float('inf')
            max_val = float('-inf')

            for i in range(n):
                curr = x * arr1[i] + y * arr2[i] + i

                min_val = min(min_val, curr)
                max_val = max(max_val, curr)

            result = max(result, max_val - min_val)

        return result
