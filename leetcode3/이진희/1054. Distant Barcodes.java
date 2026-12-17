/* 

1. 아이디어 : 모든 인접한 원소는 서로 다르게 재정렬, 모든 인접한 원소가 다름이 보장됨
            n개의 배열에서 인접하지 않으려면 특정 원소의 개수가 최대 n/2이하여야 한다.
            먼저 최대 빈도의 숫자를 배치 후에 다른 숫자를 배치한다.

2. 시간복잡도 : O(N+10000)

3. 자료구조/알고리즘 : 카운팅 배열

 */

class Solution {
    public int[] rearrangeBarcodes(int[] barcodes) {
        // 원소 재배열
        // 답은 항상 있고, 여러 배열중 하나만 return
        // 한 원소가 n/2 개 이하임을 보장

        int[] cnt = new int[10001];
        int maxNum = 0;
        int maxCnt = 0;

        for(int b : barcodes) {
            cnt[b]++;
            if(cnt[b] > maxCnt) {
                maxCnt = cnt[b];
                maxNum = b;
            }
        }

        int n = barcodes.length;
        int[] ans = new int[n];
        int idx = 0;

        for(int i=0; i<maxCnt; i++) {
            ans[idx] = maxNum;
            idx+=2;
        }
        cnt[maxNum] = 0;

        for(int i=1; i<=10000; i++) {
            while(cnt[i]>0) {
                if(idx>=n) idx = 1;

                ans[idx] = i;
                cnt[i]--;
                idx+=2;
            }
        }

        return ans;     
    }
}