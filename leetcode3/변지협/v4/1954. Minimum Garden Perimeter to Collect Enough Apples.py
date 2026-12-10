'''
1. 아이디어 :
실제로 그려보게 되면
start * 4, (start+1) * 8, (start+2) * 8, ... (end -1) * 8, end * 4
로 증가하게 됨.

2. 시간복잡도 :
o(80000)

3. 자료구조/알고리즘 :
'''

class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        n = 80000
        lst = []

        for i in range(n):
            _sum = 0
            start = i+1
            end = (i+1) * 2
            
            _sum += 8 * (end * (end - 1) // 2 - (start) * (start + 1) // 2)
            
            _sum += 4 * start
            _sum += 4 * end
            lst.append(_sum)

        # print(lst[:10])
        
        dp = [0] * n
        dp[0] = lst[0]

        for i in range(1,n):
            dp[i] = lst[i] + dp[i-1]

        # print(dp)
                
        for i,v in enumerate(dp):
            if neededApples <= v:
                return ((i+1)*2) * 4

