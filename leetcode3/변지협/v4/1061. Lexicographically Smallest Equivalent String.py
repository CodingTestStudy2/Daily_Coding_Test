'''
1. 아이디어 :
알파벳 26개를 노드로 보고, s1[i]와 s2[i]가 같은 등가 클래스라는 정보를 union-find로 합친다.
union할 때 루트 값을 더 작은 쪽으로 유지하면 각 컴포넌트의 루트가 항상 그 그룹에서 가장 작은 문자다.
baseStr의 각 문자에 대해 find()로 루트를 찾아 그 루트의 문자로 치환하면 사전순 최소 문자열이 된다.

2. 시간복잡도 :
o((n + m) * 26) — find가 path compression이 없어 최악 26단계, 실제로는 거의 상수

3. 자료구조/알고리즘 :
union-find (disjoint set), 문자열, 해시맵 (문자 <-> 인덱스)

'''

class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        alpha = 'abcdefghijklmnopqrstuvwxyz'
        n = len(alpha)
        p = list(range(n))
        dic = {a: i for i, a in enumerate(alpha)}
        dic2 = {i: a for i, a in enumerate(alpha)}

        def find(x):
            if x == p[x]:
                return x
            else:
                return find(p[x])

        def union(x, y):
            if find(y) > find(x):
                p[find(y)] = find(x)
            else:
                p[find(x)] = find(y)

        for str1, str2 in zip(s1, s2):
            tmp = sorted([str1, str2])
            union(dic[tmp[0]], dic[tmp[1]])

        ans = ''
        for b in baseStr:
            ans += dic2[p[find(dic[b])]]

        return ans
