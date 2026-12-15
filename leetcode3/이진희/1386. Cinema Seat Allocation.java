/* 

1. 아이디어 : 최대 10개의 좌석에서 연속된 특정 좌석을 파악하기
            HashMap에 선점된 좌석을 저장후 완전탐색으로 연속으로 앉을 수 있는 여부를 확인한다

2. 시간복잡도 : O(reservedSeats 길이)

3. 자료구조/알고리즘 : HashMap

 */

class Solution {
    public int maxNumberOfFamilies(int n, int[][] reservedSeats) {
        // 4명이 연속으로 앉을 수 있는 최대 칸
        // n은 최대 10억
        // 선점된 자석은 최대 만개
        // 한줄에 10개의 좌석 고정
        // 선점되지 않았을 때 -> +2

        Map<Integer, Set<Integer>> map = new HashMap<>();
        
        for(int[] seat : reservedSeats) {
            int r = seat[0];
            int s = seat[1];

            if(!map.containsKey(r)) map.put(r, new HashSet<>());
            
            map.get(r).add(s);     
        }

        int ans = (n-map.size())*2;

        for(Set<Integer> seat : map.values()) {
            boolean seat1 = true;    
            boolean seat2 = true;   
            boolean seat3 = true;   

            for(int s : seat) {
                if(s>=2 && s<=5) seat1 = false;
                if(s>=4 && s<=7) seat2 = false;
                if(s>=6 && s<=9) seat3 = false;
            }

            if(seat1 && seat3) ans+=2;
            else if(seat1 || seat2 || seat3) ans++;
        }

        return ans;
    }
}