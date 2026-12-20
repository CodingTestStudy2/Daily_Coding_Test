/*

1. 아이디어 : union-find로 친구 관계를 관리한다.
            각 요청의 두 그룹을 합쳤을 때 제한된 두 사람이 같은 그룹이 되는지 확인한다.
            제한에 걸리지 않는 요청만 수락하고 두 그룹을 합친다.

2. 시간복잡도 : O(N + Q * (R + 1) * α(N)) (Q: 요청 수, R: 제한 수)

3. 자료구조/알고리즘 : union-find

 */
class Solution {
    int[] parent;
    int[] size;

    public boolean[] friendRequests(int n, int[][] restrictions, int[][] requests) {
        parent = new int[n];
        size = new int[n];
        for(int i=0; i<n; i++) {
            parent[i] = i;
            size[i] = 1;
        }

        boolean[] ans = new boolean[requests.length];
        for(int i=0; i<requests.length; i++) {
            int a = find(requests[i][0]);
            int b = find(requests[i][1]);
            boolean possible = true;

            for(int[] restriction : restrictions) {
                int x = find(restriction[0]);
                int y = find(restriction[1]);
                if((a == x && b == y) || (a == y && b == x)) {
                    possible = false;
                    break;
                }
            }

            if(possible) {
                ans[i] = true;
                union(a, b);
            }
        }

        return ans;
    }

    private void union(int a, int b) {
        if(a == b) return;
        if(size[a] < size[b]) {
            int temp = a;
            a = b;
            b = temp;
        }
        parent[b] = a;
        size[a] += size[b];
    }

    private int find(int x) {
        if(parent[x] == x) return x;
        return parent[x] = find(parent[x]);
    }
}
