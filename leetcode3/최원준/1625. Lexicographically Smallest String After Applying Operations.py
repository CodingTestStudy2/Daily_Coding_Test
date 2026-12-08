from collections import deque

class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        visited = {s}
        queue = deque([s])
        ans = s
        n = len(s)

        while queue:
            curr = queue.popleft()
            ans = min(ans, curr)

            # 1. Add
            digits = list(curr)

            for i in range(1, n, 2):
                digits[i] = str((int(digits[i]) + a) % 10)

            added = "".join(digits)

            # 2. Rotate
            rotated = curr[-b:] + curr[:-b]

            if added not in visited:
                queue.append(added)
            if rotated not in visited:
                queue.append(rotated)
                
            visited.add(added)
            visited.add(rotated)

        return ans
