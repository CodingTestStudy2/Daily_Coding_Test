from collections import Counter
from math import factorial

class Solution:
    def countGoodIntegers(self, n: int, k: int) -> int:

        def get_palindromes(n):
            alist = []
            path = [0] * n

            def backtrack(i):
                if i == (n + 1) // 2:
                    alist.append(int("".join(map(str, path))))
                    return

                start = 1 if i == 0 else 0

                for digit in range(start, 10):
                    path[i] = digit
                    path[n - 1 - i] = digit

                    backtrack(i + 1)

            backtrack(0)
            return alist

        ans = 0
        visited = set()

        for pal in get_palindromes(n):
            if pal % k != 0:
                continue

            key = "".join(sorted(str(pal)))

            if key in visited:
                continue

            visited.add(key)
            counter = Counter(key)

            numerator = (n - counter["0"]) * factorial(n - 1)
            denominator = 1

            for count in counter.values():
                denominator *= factorial(count)

            ans += numerator // denominator

        return ans
