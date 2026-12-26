class Solution:
    def checkValidGrid(self, grid: list[list[int]]) -> bool:
        if grid[0][0] != 0:
            return False
        
        pos = defaultdict()
        n = len(grid)

        for i in range(n):
            for j in range(n):
                pos[grid[i][j]] = [i, j]
        
        def is_valid(start, end):
            x1, y1 = start
            x2, y2 = end

            if abs(x1-x2) == 2 and abs(y1-y2) == 1:
                return True
            if abs(x1-x2) == 1 and abs(y1-y2) == 2:
                return True
            return False
        
        for i in range(1, len(pos)):
            prev = pos[i-1]
            curr = pos[i]

            if not is_valid(prev, curr):
                return False
        return True
