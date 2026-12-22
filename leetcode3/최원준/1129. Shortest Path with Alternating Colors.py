#

'''
1. 아이디어 :
가장 가까운 거리 하나만 구하는줄 알고 우선순위큐(힙)을 사용했었는데 헷갈렸습니다.
그냥 큐로 해결할 수도 있었지만, 작성한 코드를 활용하고자 그대로 사용.

가장 가까운 것들을 꺼내면서 방문할때마다 해당 위치를 업데이트

2. 시간복잡도 :
    O(n + n + nlogn)

3. 자료구조/알고리즘 :
우선순위 큐

'''

class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        
        # -1: start
        # 0: red
        # 1: blue
        red_edge = defaultdict(set)
        blue_edge = defaultdict(set)

        for u, v in redEdges:
            red_edge[u].add(v)
        
        for u, v in blueEdges:
            blue_edge[u].add(v)

        visited = [[-1,-1] for _ in range(n)] # last_color, shortest distance
        min_heap = [[0,0,0], [0,1,0]]

        while min_heap:
            distance, last_color, node = heapq.heappop(min_heap)
            
            if visited[node][last_color] != -1:
                continue
            visited[node][last_color] = distance
            
            if last_color == 0: # next = blue
                for next_node in blue_edge[node]:
                    heapq.heappush(min_heap, [distance+1, 1, next_node])
            
            elif last_color == 1:
                for next_node in red_edge[node]:
                    heapq.heappush(min_heap, [distance+1, 0, next_node])

        ans = []

        for red, blue in visited:
            if red == -1 or blue == -1:
                ans.append(max(red, blue))
            else:
                ans.append(min(red, blue))
        
        return ans
