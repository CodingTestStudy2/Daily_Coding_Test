#

'''
1. 아이디어 :
dp문제
dp[i] = (dp[i-1] + dp[i-2] + bk[i-1]*2) % MOD | 로 끝나는 배열과
bk[i] = (dp[i-2] + bk[i-1]) % MOD ㄴ 로 끝나는 배열을 유지합니다

2. 시간복잡도 :
    O(n)

3. 자료구조/알고리즘 :
dp

'''
class Solution:
    def numTilings(self, n: int) -> int:
        '''
        1: 1
        2: 2 | 1
        3: 5 | 3
        4: 11
        5: 24

        | 세로 도미노2 추가 n-1
        = 가로 도미노2 추가 n-2
        ㄴ 빈칸 도미노3 추가*2 n-1

        빈칸 도미노(ㄴ)
        ||ㄴ
        |ㄴ-

        '''

        MOD = 1_000_000_007

        dp = [0] * (n+1)
        bk = [0] * (n+1)

        dp[0] = 1
        dp[1] = 1
        bk[1] = 0

        for i in range(2, n+1):
            dp[i] = (dp[i-1] + dp[i-2] + bk[i-1]*2) % MOD
            bk[i] = (dp[i-2] + bk[i-1]) % MOD
        
        return dp[n]
        
