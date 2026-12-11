'''
문제 풀이 시간 부족.
스터디 끝나고 다시 풀어봐야할듯.
'''

from collections import deque
class Solution:
    def highestRankedKItems(self, grid: list[list[int]], pricing: list[int], start: list[int], k: int) -> list[list[int]]:
        n = len(grid[0])
        m = len(grid)

        visited = [[False for _ in range(n)] for _ in range(m)]
        # print(visited)
        dq = deque()

        start_x,start_y = start[1],start[0]
        dq.append((0,0,start_x,start_y)) # distance, price, row, col
        # print(start_x, start_y)
        visited[start_y][start_x] = True

        directions = [(0,1),(0,-1),(1,0),(-1,0)]

        ans = []

        while dq:
            distance, price, x, y = dq.popleft()

            if grid[y][x] != 1 and grid[y][x] != 0:
                ans.append((distance,grid[y][x],x,y))

            for dx,dy in directions:
                if 0 <= x+dx < n and 0 <= y+dy < n and grid[y+dy][x+dx] != 0 and not visited[y+dy][x+dx]:
                    dq.append((distance+1,0,x+dx,y+dy))
                    visited[y+dy][x+dx] = True
            
        print(ans)