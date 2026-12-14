/*
1. 아이디어:
   - dp[i][j]에 앞에서 i개의 원소를 j개의 구간으로 나누었을 때의 최소 낭비 공간을 저장
   - 마지막 구간의 시작점을 뒤로 이동하며 최댓값과 합을 구하고 최소값을 갱신

2. 시간복잡도: O(K*N^2)

3. 자료구조/알고리즘: DP
*/

class Solution {
    public int minSpaceWastedKResizing(int[] nums, int k) {
        int n = nums.length;
        int[][] dp = new int[n+1][k+2];

        for(int i=0; i<=n; i++) {
            for(int j=0; j<=k+1; j++) {
                dp[i][j] = Integer.MAX_VALUE;
            }
        }
        dp[0][0] = 0;

        for(int i=1; i<=n; i++) {
            for(int j=1; j<=Math.min(i, k+1); j++) {
                int max = 0;
                int sum = 0;

                for(int start=i; start>=j; start--) {
                    max = Math.max(max, nums[start-1]);
                    sum += nums[start-1];
                    if(dp[start-1][j-1] == Integer.MAX_VALUE) continue;

                    int wasted = max*(i-start+1) - sum;
                    dp[i][j] = Math.min(dp[i][j], dp[start-1][j-1] + wasted);
                }
            }
        }

        return dp[n][Math.min(n, k+1)];
    }
}
