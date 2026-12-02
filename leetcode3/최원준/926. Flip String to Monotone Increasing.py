#

'''
1. 아이디어 :
뒤에서부터 index i까지 0일때 바꿔야하는 갯수를 counter로 구합니다
앞에서부터 i번째까지 0일때 뒤집어야하는 갯수 + i+1번쨰부터 끝까지 1일떄의 갯수를 구합니다

2. 시간복잡도 :
    O(n + n)

3. 자료구조/알고리즘 :
-

'''
class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        n = len(s)
        counter = [0] * n
        total = 0
        for i in range(n-1,-1,-1):
            if s[i] == "0":
                total += 1
            counter[i] = total
        

        ans = float('inf')
        total = 0
        for i in range(n):
            ans = min(ans, total+ counter[i])
            if s[i] == "1":
                total += 1
        return min(ans, total)
                
