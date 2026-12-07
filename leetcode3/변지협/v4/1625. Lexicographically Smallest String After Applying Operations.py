'''
실패 (오답 — 테스트케이스 2/3 불일치)

1. 아이디어 :
BFS로 (현재 문자열, a를 더한 횟수, b만큼 회전한 횟수) 상태를 탐색한다.
a 연산은 홀수 인덱스에만 적용되므로 a를 k번 더하는 것은 (a*k) % 10 을 한 번 더하는 것과 같다.
b 회전도 마찬가지로 누적할 수 있어서 각 단계는 회전 → 더하기 순서로 적용한다.
회전 횟수가 문자열 길이 n에 도달하면 더 이상 새 상태가 없으므로 종료한다.
가능한 모든 결과를 set에 모아 사전순 최솟값을 반환한다.

2. 시간복잡도 :
o(10 * n * n) — 상태 (a 배수 10가지 x 회전 n가지) x 문자열 연산 o(n)

3. 자료구조/알고리즘 :
BFS, deque, set

'''

from collections import deque

class Solution:
    def rotate(self, s, b):
        dq = deque()
        for i in s:
            dq.append(i)

        for _ in range(b):
            elem = dq.popleft()
            dq.append(elem)

        return ''.join(dq)

    def plus(self, s, a):
        lst = []
        for i,v in enumerate(s):
            if i % 2 == 0:
                lst.append(v)
            else:
                tmp = int(v) + a
                tmp = tmp if tmp < 10 else tmp - 10
                lst.append(str(tmp))

        return ''.join(lst)

    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        n = len(s)
        ans = set()
        queue = deque()

        for i in range(10):
            queue.append((s, i,0))

        while queue:
            curr, a_mul, b_mul = queue.popleft()
            nxt = self.plus(self.rotate(s,b_mul * b), int(str(a_mul * a)[-1]))
            ans.add(nxt)

            if b_mul == n:
                continue

            queue.append((nxt, a_mul,b_mul + 1))

        return sorted(list(ans))[0]
