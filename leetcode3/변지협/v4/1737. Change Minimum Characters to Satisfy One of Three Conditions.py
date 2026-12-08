'''
1. 아이디어 :
a,b 두개의 문자열이 주어졌을때, 세가지 조건중 하나를 만족
a-z까지 가상의 선이 있다고 생각하고 이거를 기준으로 a,b를 나누고 숫자름 셈.

2. 시간복잡도 :
o((n + m) * 26)

3. 자료구조/알고리즘 :
'''
from collections import Counter
class Solution:
    def both(self, a):
        n = len(a)
        # print(Counter(a))
        val = sorted(Counter(a).items(), key= lambda x: x[1], reverse=True)[0][1]
        return n-val

    def atob(self,a,b):
        ans = 10e9
        
        for i in range(25):
            # print(i,ans)
            tmp = 0
            for j in a:
                if int(j) > i+0.5:
                    tmp += 1
            
            for j in b:
                if int(j) < i+0.5:
                    tmp += 1
            
            ans = min(tmp,ans)

        return ans

    def minCharacters(self, a: str, b: str) -> int:
        alpha = 'abcdefghijklmnopqrstuvwxyz'
        dic = {v:str(i) for i,v in enumerate(alpha)}

        a_num = []
        b_num = []
        
        for i in a:
            a_num.append(dic[i])
        
        for i in b:
            b_num.append(dic[i])
        
        return min(self.both(a_num) + self.both(b_num), self.atob(a_num,b_num), self.atob(b_num,a_num))