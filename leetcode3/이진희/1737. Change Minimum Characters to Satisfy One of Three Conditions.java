class Solution {
    public int minCharacters(String a, String b) {
        // 최소 명령어 횟수 구하기
        // a를 교체하거나 b를 교체하거나

        int[] aCnt = new int[26];
        int[] bCnt = new int[26];

        for(int i=0; i<a.length(); i++) {
            aCnt[a.charAt(i)-'a']++;
        }
        for(int i=0; i<b.length(); i++) {
            bCnt[b.charAt(i)-'b']++;
        }

        // 가장 변경이 작은 글자 구하기
        int min = 1000000;
        for(int i=0; i<26; i++) {
            int diff = a.length()-aCnt[i] + b.length()-bCnt[i];
            min = Math.min(min, diff);
        }

        for(int)

    }
}