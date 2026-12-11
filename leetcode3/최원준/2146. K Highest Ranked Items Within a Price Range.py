#

'''
1. 아이디어 :
최소힙에 거리, 가격, row, col 가격을 담아서 정렬을 유지한다.
거리가 가까운것부터 계산

2. 시간복잡도 :
    O(n * m)

3. 자료구조/알고리즘 :
다익스트라

'''
class Solution:
    def highestRankedKItems(self, grid: list[list[int]], pricing: list[int], start: list[int], k: int) -> list[list[int]]:
        n = len(grid)
        m = len(grid[0])

        candid = []
        
        dx = [0,0,1,-1]
        dy = [1,-1,0,0]

        min_heap = []
        heapq.heappush(min_heap, [0, grid[start[0]][start[1]], start[0], start[1]])
        # distance, price, row, col

        while min_heap:
            distance, price, row, col = heapq.heappop(min_heap)
            if grid[row][col] == 0:
                continue
            if price > 1 and pricing[0] <= price <= pricing[1]:
                candid.append([row, col])

                if len(candid) == k:
                    return candid

            grid[row][col] = 0

            for i in range(4):
                mx = row + dx[i]
                my = col + dy[i]

                if mx <0 or mx >= n or my <0 or my >= m or grid[mx][my] == 0:
                    continue
                
                heapq.heappush(min_heap, [distance+1, grid[mx][my], mx, my])
        
        return candid
            

