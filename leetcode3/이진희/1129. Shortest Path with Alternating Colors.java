class Solution {
    private List<List<Integer>> redGraph = new ArrayList<>();
    private List<List<Integer>> blueGraph = new ArrayList<>();
    private boolean[][] visited;
    private int[] ans;

    public int[] shortestAlternatingPaths(int n, int[][] redEdges, int[][] blueEdges) {
        visited = new boolean[n][2];
        ans = new int[n];

        for(int i=0; i<n; i++) {
            redGraph.add(new ArrayList<>());
            blueGraph.add(new ArrayList<>());
        }   

        for(int[] edge : redEdges) {
            redGraph.get(edge[0]).add(edge[1]);
        }
        for(int[] edge : blueEdges) {
            blueGraph.get(edge[0]).add(edge[1]);
        }

        bfs();

        return ans;
    }

    private void bfs() {
        Deque<int[]> dq = new ArrayDeque<>();
        visited[0][0] = true;
        visited[0][1] = true;

        while(!dq.isEmpty()) {
            int[] curr = dq.poll();
            int 
        }

        dq.add()
    }
}