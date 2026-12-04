class Solution:
    def smallestEquivalentString(
        self, s1: str, s2: str, baseStr: str
    ) -> str:

        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px < py:
                parent[py] = px
            elif px > py:
                parent[px] = py

        for x, y in zip(s1, s2):
            union(x, y)

        return "".join(find(c) for c in baseStr)
