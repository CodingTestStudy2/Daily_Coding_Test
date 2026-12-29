class Solution:
    def assignEdgeWeights(
        self, edges: list[list[int]], queries: list[list[int]]
    ) -> list[int]:

        MOD = 10**9 + 7
        n = len(edges) + 1

        graph = [[] for _ in range(n + 1)]
        query_graph = [[] for _ in range(n + 1)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        for i, (u, v) in enumerate(queries):
            if u != v:
                query_graph[u].append((v, i))
                query_graph[v].append((u, i))

        # Union Find
        root = list(range(n + 1))
        size = [1] * (n + 1)
        ancestor = list(range(n + 1))

        def find(x):
            while x != root[x]:
                root[x] = root[root[x]]
                x = root[x]
            return x

        def union(u, v):
            u, v = find(u), find(v)

            if size[u] < size[v]:
                u, v = v, u

            root[v] = u
            size[u] += size[v]

            return u

        # DFS로 부모, 깊이, 방문 순서 계산
        parent = [0] * (n + 1)
        depth = [0] * (n + 1)
        order = []
        stack = [1]

        while stack:
            u = stack.pop()
            order.append(u)

            for v in graph[u]:
                if v == parent[u]:
                    continue

                parent[v] = u
                depth[v] = depth[u] + 1
                stack.append(v)

        # 경우의 수 전처리
        ways = [0] * n
        ways[1] = 1

        for i in range(2, n):
            ways[i] = ways[i - 1] * 2 % MOD

        answer = [0] * len(queries)
        visited = [False] * (n + 1)

        # 역순 DFS: 자식부터 부모 방향으로 처리
        for u in reversed(order):
            visited[u] = True

            for v, i in query_graph[u]:
                if visited[v]:
                    lca = ancestor[find(v)]
                    distance = depth[u] + depth[v] - 2 * depth[lca]
                    answer[i] = ways[distance]

            if parent[u]:
                r = union(u, parent[u])
                ancestor[r] = parent[u]

        return answer
