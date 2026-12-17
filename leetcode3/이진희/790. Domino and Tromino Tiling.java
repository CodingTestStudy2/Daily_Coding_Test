/*

1. 아이디어 : 두 도형을 조합해서 만들 수 있는 2*n 크기의 모든 조합 구하기
            DP의 수학적 원리 활용

2. 시간복잡도 : O(N)

3. 자료구조/알고리즘 : DP

 */

class Solution {
    public int numTilings(int n) {
        if(n <= 2) return n;

        // DP
        int MOD = 1000000007;
        // n=1 1
        // n=2 2
        // n=3 5
        // n=4 11

        long[] dp = new long[n+1];

        dp[0] = 1;
        dp[1] = 1;
        dp[2] = 2;

        for(int i=3; i<=n; i++) {
            dp[i] = (2*dp[i-1]+dp[i-3])%MOD;
        }

        return (int)dp[n];
    }
}