/*
1. 아이디어: 각 문자의 등장 횟수를 비트로 나타내고 경로의 XOR 값으로 팰린드롬 가능 여부를 확인
            Euler Tour와 Fenwick Tree로 문자 변경을 서브트리에 반영하고, LCA로 경로를 계산

2. 시간복잡도: O((N + Q) log N)

3. 자료구조/알고리즘: Tree, Euler Tour, Binary Lifting, Fenwick Tree, XOR
*/

import java.util.*;

class Solution {
    private List<Integer>[] adj;
    private int[][] up;
    private int[] depth;
    private int[] tin, tout;
    private int[] bitTree;
    private int timer;
    private int LOG;
    private int n;

    public List<Boolean> palindromePath(int n, int[][] edges, String s, String[] queries) {
        this.n = n;
        this.LOG = 32 - Integer.numberOfLeadingZeros(n);
        this.adj = new ArrayList[n];
        for (int i = 0; i < n; i++) {
            adj[i] = new ArrayList<>();
        }
        for (int[] edge : edges) {
            adj[edge[0]].add(edge[1]);
            adj[edge[1]].add(edge[0]);
        }

        this.up = new int[n][LOG];
        this.depth = new int[n];
        this.tin = new int[n];
        this.tout = new int[n];
        this.timer = 0;

        buildTree();

        this.bitTree = new int[n + 2];
        int[] curMask = new int[n];
        for (int i = 0; i < n; i++) {
            curMask[i] = 1 << (s.charAt(i) - 'a');
            rangeXorUpdate(tin[i], tout[i], curMask[i]);
        }

        List<Boolean> answer = new ArrayList<>();

        for (String q : queries) {
            String[] parts = q.split(" ");
            if (parts[0].equals("update")) {
                int u = Integer.parseInt(parts[1]);
                char c = parts[2].charAt(0);
                int newMask = 1 << (c - 'a');
                if (curMask[u] != newMask) {
                    int delta = curMask[u] ^ newMask;
                    rangeXorUpdate(tin[u], tout[u], delta);
                    curMask[u] = newMask;
                }
            } else {
                int u = Integer.parseInt(parts[1]);
                int v = Integer.parseInt(parts[2]);
                int lca = getLCA(u, v);

                int pathMask = queryPref(tin[u]) ^ queryPref(tin[v]) ^ curMask[lca];
                // 켜진 비트가 0개 또는 1개인지 판별
                answer.add((pathMask & (pathMask - 1)) == 0);
            }
        }

        return answer;
    }

    private void buildTree() {
        int[] stack = new int[n];
        int[] nextIndex = new int[n];
        int size = 0;
        stack[size++] = 0;
        tin[0] = ++timer;

        while (size > 0) {
            int curr = stack[size - 1];
            if (nextIndex[curr] == adj[curr].size()) {
                tout[curr] = timer;
                size--;
                continue;
            }

            int next = adj[curr].get(nextIndex[curr]++);
            if (next == up[curr][0]) continue;

            depth[next] = depth[curr] + 1;
            up[next][0] = curr;
            for (int i = 1; i < LOG; i++) {
                up[next][i] = up[up[next][i - 1]][i - 1];
            }
            tin[next] = ++timer;
            stack[size++] = next;
        }
    }

    private int getLCA(int u, int v) {
        if (depth[u] < depth[v]) {
            int temp = u;
            u = v;
            v = temp;
        }

        int diff = depth[u] - depth[v];
        for (int i = 0; i < LOG; i++) {
            if (((diff >> i) & 1) == 1) {
                u = up[u][i];
            }
        }

        if (u == v) return u;

        for (int i = LOG - 1; i >= 0; i--) {
            if (up[u][i] != up[v][i]) {
                u = up[u][i];
                v = up[v][i];
            }
        }
        return up[u][0];
    }

    // 차분 배열을 이용한 구간 XOR 업데이트 [l, r]
    private void rangeXorUpdate(int l, int r, int val) {
        add(l, val);
        add(r + 1, val);
    }

    private void add(int idx, int val) {
        while (idx <= n) {
            bitTree[idx] ^= val;
            idx += idx & -idx;
        }
    }

    // 루트에서 해당 노드까지의 누적 XOR 값 조회
    private int queryPref(int idx) {
        int res = 0;
        while (idx > 0) {
            res ^= bitTree[idx];
            idx -= idx & -idx;
        }
        return res;
    }
}