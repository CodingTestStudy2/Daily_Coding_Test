
class Solution:
    def palindromePath(
        self,
        n: int,
        edges: list[list[int]],
        s: str,
        queries: list[str]
    ) -> list[bool]:

        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        values = [1 << (ord(c) - ord('a')) for c in s]

        LOG = n.bit_length()

        parent = [[0] * n for _ in range(LOG)]
        depth = [0] * n
        prefix = [0] * n
        tin = [0] * n
        tout = [0] * n

        # 1. Euler Tour + Prefix XOR
        timer = 0
        stack = [(0, 0, False)]

        while stack:
            u, p, exiting = stack.pop()

            if exiting:
                tout[u] = timer
                continue

            tin[u] = timer
            timer += 1

            parent[0][u] = p

            if u == 0:
                prefix[u] = values[u]
            else:
                depth[u] = depth[p] + 1
                prefix[u] = prefix[p] ^ values[u]

            stack.append((u, p, True))

            for v in graph[u]:
                if v != p:
                    stack.append((v, u, False))

        # 2. Binary Lifting
        for k in range(1, LOG):
            for u in range(n):
                parent[k][u] = parent[k - 1][parent[k - 1][u]]

        def lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u

            diff = depth[u] - depth[v]

            for k in range(LOG):
                if diff & (1 << k):
                    u = parent[k][u]

            if u == v:
                return u

            for k in range(LOG - 1, -1, -1):
                if parent[k][u] != parent[k][v]:
                    u = parent[k][u]
                    v = parent[k][v]

            return parent[0][u]

        # 3. Fenwick Tree
        bit = [0] * (n + 1)

        def update(i, delta):
            i += 1

            while i <= n:
                bit[i] ^= delta
                i += i & -i

        def query(i):
            i += 1
            result = 0

            while i > 0:
                result ^= bit[i]
                i -= i & -i

            return result

        def get_prefix(u):
            return prefix[u] ^ query(tin[u])

        # 4. Process Queries
        ans = []

        for q in queries:
            command, u, v = q.split()
            u = int(u)

            if command == "update":
                new_mask = 1 << (ord(v) - ord('a'))
                delta = values[u] ^ new_mask

                update(tin[u], delta)
                update(tout[u], delta)

                values[u] = new_mask

            else:
                v = int(v)
                ancestor = lca(u, v)

                mask = (
                    get_prefix(u)
                    ^ get_prefix(v)
                    ^ values[ancestor]
                )

                ans.append(mask.bit_count() <= 1)

        return ans
