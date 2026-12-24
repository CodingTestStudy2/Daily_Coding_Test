/* 

1. 아이디어 : 문자열에서 팰린드롬 구조중 가장 긴 두개의 문자열을 구한다
            두 문자열 길이의 합 return

2. 시간복잡도 : O(N^3*N) (3가지 경우의 수)

3. 자료구조/알고리즘 : dfs, 팰린드롬 판별

 */

class Solution {
    private int ans;
    public int maxProduct(String s) {
        // 팰린드롬 문자열 찾기
        // 각 최장 두개의 팰린드롬 길이의 곱

        dfs(s, new StringBuilder(), new StringBuilder(), 0);
        return ans;
    }

    private void dfs(String s, StringBuilder sb1, StringBuilder sb2, int idx) {
        if(idx == s.length()) {
            if(isPalindrom(sb1.toString()) && isPalindrom(sb2.toString())) {
                ans = Math.max(ans, sb1.length()*sb2.length());
            }
            return;
        }

        char c = s.charAt(idx);

        sb1.append(c);
        dfs(s, sb1, sb2, idx+1);
        sb1.deleteCharAt(sb1.length()-1);

        sb2.append(c);
        dfs(s, sb1, sb2, idx+1);
        sb2.deleteCharAt(sb2.length()-1);

        dfs(s, sb1, sb2, idx+1);
    }

    private boolean isPalindrom(String s) {
        int l = 0;
        int r = s.length()-1;

        while(l<r) {
            if(s.charAt(l++) != s.charAt(r--)) return false;
        }
        return true;
    }
}