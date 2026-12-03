#.

'''
1. 아이디어 :
모든 grid를 순회하고, grid마다 radius를 증가시키면서 꼭지점 4개를 만들고 계산합니다.

2. 시간복잡도 :
    O(n*n*n*n)

3. 자료구조/알고리즘 :
최소힙, 해시

'''
class Solution:
    def getBiggestThree(self, grid: list[list[int]]) -> list[int]:
        n = len(grid)
        m = len(grid[0])

        min_heap = []
        visited = set()

        def get_corner_sum(corner):
            return grid[corner[0]][corner[1]]

        def get_side_sum(s, e):
            x1, y1 = s
            x2, y2 = e

            x_dir = 1 if x2 >= x1 else -1
            y_dir = 1 if y2 >= y1 else -1

            total = grid[x1][y1]

            x, y = x1, y1

            while x != x2 and y != y2:
                x += x_dir
                y += y_dir
                total += grid[x][y]

            return total

        def get_sums(x, y, radius):
            if radius == 0:
                return grid[x][y]

            p1 = [x-radius, y] # 12시
            p2 = [x, y+radius] # 3시
            p3 = [x+radius, y] # 6시
            p4 = [x, y-radius] # 9시

            if (x-radius < 0 or x+radius >= n
                    or y-radius < 0 or y+radius >= m):
                return -1

            total = 0
            total += get_side_sum(p1, p2)
            total += get_side_sum(p2, p3)
            total += get_side_sum(p3, p4)
            total += get_side_sum(p4, p1)

            total -= (
                get_corner_sum(p1)
                + get_corner_sum(p2)
                + get_corner_sum(p3)
                + get_corner_sum(p4)
            )

            return total

        for row in range(n):
            for col in range(m):
                for radius in range(min(n, m)):
                    total = get_sums(row, col, radius)

                    if total == -1:
                        break

                    if total in visited:
                        continue

                    visited.add(total)
                    heapq.heappush(min_heap, total)

                    if len(min_heap) > 3:
                        removed = heapq.heappop(min_heap)
                        visited.remove(removed)

        return sorted(min_heap, reverse=True)
