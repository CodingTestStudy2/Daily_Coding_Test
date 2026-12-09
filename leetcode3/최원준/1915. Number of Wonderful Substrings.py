from collections import defaultdict

class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        counter = defaultdict(int)
        state = [0] * 10
        counter[tuple(state)] = 1

        ans = 0

        for c in word:
            idx = ord(c) - ord('a')
            state[idx] = 1 - state[idx]

            # 모든 문자가 짝수 번 등장
            ans += counter[tuple(state)]

            # 정확히 하나의 문자만 홀수 번 등장
            for i in range(10):
                state[i] = 1 - state[i]
                ans += counter[tuple(state)]
                state[i] = 1 - state[i]

            counter[tuple(state)] += 1

        return ans
