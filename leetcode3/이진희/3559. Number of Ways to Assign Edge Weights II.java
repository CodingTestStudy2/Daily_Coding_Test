/*

1. 아이디어 : 트리의 LCA와 수학적 성질 활용
             1차: 각 질의마다 경로를 탐색하면 O(NQ)이므로 탈락
             2차: Binary Lifting으로 LCA를 구하고, 두 노드 사이의 거리를 계산
                  경로의 간선 개수가 distance라면 홀수 합을 만드는 경우의 수는
                  전체 경우의 수의 절반인 2^(distance - 1)

2. 시간복잡도 : O((N + Q) * logN)

3. 자료구조/알고리즘 : BFS, Binary Lifting, LCA

 */

import java.util.*;

class Solution {
    private static final int MOD = 1_000_000_007;
    private List<List<Integer>> graph;
    private int[][] parent;
    private int[] depth;
    private int log;

    public int[] assignEdgeWeights(int[][] edges, int[][] queries) {
        int n = edges.length + 1;
        log = 1;

        while ((1 << log) <= n) {
            log++;
        }

        graph = new ArrayList<>();
        parent = new int[log][n + 1];
        depth = new int[n + 1];

        for (int i = 0; i <= n; i++) {
            graph.add(new ArrayList<>());
        }

        for (int[] edge : edges) {
            int u = edge[0];
            int v = edge[1];

            graph.get(u).add(v);
            graph.get(v).add(u);
        }

        buildTree(n);

        int[] powersOfTwo = new int[n + 1];
        powersOfTwo[0] = 1;

        for (int i = 1; i <= n; i++) {
            powersOfTwo[i] = (int) ((long) powersOfTwo[i - 1] * 2 % MOD);
        }

        int[] answer = new int[queries.length];

        for (int i = 0; i < queries.length; i++) {
            int u = queries[i][0];
            int v = queries[i][1];
            int ancestor = findLca(u, v);
            int distance = depth[u] + depth[v] - 2 * depth[ancestor];

            answer[i] = distance == 0 ? 0 : powersOfTwo[distance - 1];
        }

        return answer;
    }

    private void buildTree(int n) {
        Arrays.fill(depth, -1);
        Deque<Integer> queue = new ArrayDeque<>();
        queue.add(1);
        depth[1] = 0;

        while (!queue.isEmpty()) {
            int current = queue.poll();

            for (int next : graph.get(current)) {
                if (depth[next] != -1) continue;

                depth[next] = depth[current] + 1;
                parent[0][next] = current;
                queue.add(next);
            }
        }

        for (int level = 1; level < log; level++) {
            for (int node = 1; node <= n; node++) {
                int middle = parent[level - 1][node];
                parent[level][node] = parent[level - 1][middle];
            }
        }
    }

    private int findLca(int u, int v) {
        if (depth[u] < depth[v]) {
            int temp = u;
            u = v;
            v = temp;
        }

        int difference = depth[u] - depth[v];

        for (int level = 0; level < log; level++) {
            if ((difference & (1 << level)) != 0) {
                u = parent[level][u];
            }
        }

        if (u == v) return u;

        for (int level = log - 1; level >= 0; level--) {
            if (parent[level][u] != parent[level][v]) {
                u = parent[level][u];
                v = parent[level][v];
            }
        }

        return parent[0][u];
    }
}
