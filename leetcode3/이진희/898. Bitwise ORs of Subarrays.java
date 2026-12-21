/*

1. 아이디어 : 현재 원소에서 끝나는 부분 배열의 OR 결과를 구한다.
            이전 결과에 현재 원소를 OR하고, 모든 결과를 집합에 저장한다.

2. 시간복잡도 : O(N*32)

3. 자료구조/알고리즘 : 해시셋, 비트 연산

 */

class Solution {
    public int subarrayBitwiseORs(int[] arr) {
        Set<Integer> ans = new HashSet<>();
        Set<Integer> prev = new HashSet<>();

        for(int num : arr) {
            Set<Integer> cur = new HashSet<>();
            cur.add(num);

            for(int value : prev) {
                cur.add(value | num);
            }

            ans.addAll(cur);
            prev = cur;
        }

        return ans.size();
    }
}
