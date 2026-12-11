class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        MOD = 1_000_000_000 + 7
        min_heap = []
        for num in nums:
            heapq.heappush(min_heap, num)
        
        for i in range(k):
            heapq.heappush(min_heap, heapq.heappop(min_heap)+1)
        
        ans = 1
        while min_heap:
            ans = (ans*heapq.heappop(min_heap)) % MOD
        return ans 
