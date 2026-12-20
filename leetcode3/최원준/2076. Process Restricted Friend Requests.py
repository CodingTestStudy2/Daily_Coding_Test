class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        
        par = list(range(n))
        size = [1] * n

        def find(a):
            if par[a] != a:
                par[a] = find(par[a])
            return par[a]
        
        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra == rb:
                return False
            
            if size[ra] < size[rb]:
                ra, rb = rb, ra

            par[rb] = ra
            size[ra] += size[rb]
            return True
        
        ans = []
        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:
                ans.append(True)
                continue
            
            valid = True

            for x, y in restrictions:
                rx, ry = find(x), find(y)

                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    valid = False
                    break
            if valid:
                union(u, v)
            ans.append(valid)
        
        return ans
