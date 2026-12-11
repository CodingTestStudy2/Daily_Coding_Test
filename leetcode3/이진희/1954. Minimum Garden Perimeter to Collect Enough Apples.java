/*
1. 아이디어:
   - 정사각형 한변을 len으로 두고 1씩 증가시켜가며 사과 누적, 누적된 값이 need이상이 되는 첫 값 찾기
   - 

2. 시간복잡도: O(N^2n(n+1)(2n+1))

3. 자료구조/알고리즘: 수학
*/

class Solution {
    public long minimumPerimeter(long neededApples) {
        long len = 0L;
        long sum = 0L;

        while(sum < neededApples) {
            len++;
            sum += cntApple(len);
        }
        return len*8;
    }

    private long cntApple(long len) {
        return 12*len*len;
    }
}