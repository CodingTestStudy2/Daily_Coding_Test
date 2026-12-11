'''
1. 아이디어 :
곱을 최대화하려면 가장 작은 수를 키우는 게 항상 이득이므로,
최소 힙에서 최솟값을 꺼내 1 더한 뒤 다시 넣는 작업을 k번 반복한다.
마지막에 모든 원소를 곱하면서 mod(1e9 + 7)를 취한다.

2. 시간복잡도 :
o((n + k) log n)

3. 자료구조/알고리즘 :
최소 힙(heapq), 그리디

'''

import heapq


class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        heapq.heapify(nums)

        for _ in range(k):
            minimum = heapq.heappop(nums)
            heapq.heappush(nums, minimum + 1)

        ans = 1

        for num in nums:
            ans *= num
            ans %= int(1e9 + 7)

        return ans
