/* 2차 풀이

1. 아이디어 : 문자열을 전부 탐색하며 정답 후보 판단
             가지치기 
             1. 정답길이 > 현재 문자열길이 SKIP
             2. 원본길이 < 현재 문자열길이 SKIP

2. 시간복잡도 : O(D*N) (D = dictionary 단어 수, N = 문자열 s의 길이)

3. 자료구조/알고리즘 : 포인터

 */

class Solution {

    public String findLongestWord(String s, List<String> dictionary) {

        String ans = "";

        for(String word : dictionary) {
            // 가지치기
            if(word.length() > s.length()) continue;
            if(word.length() < ans.length()) continue;

            if(checkWord(s, word)) {
                if(ans.length() < word.length() || ans.length() == word.length() && ans.compareTo(word) > 0) {
                    ans = word;
                }
            }
        }
        return ans;
    }

    // word가 만들 수 있는지 check
    private boolean checkWord(String s, String w) {

        // 원본에서 그 문자열을 만들 수 있는지 판단
        int wl = 0; 
        int sl = 0;

        while(sl < s.length() && wl < w.length()) {
            if(w.charAt(wl) == s.charAt(sl)) wl++;
            sl++;
        }

        return wl == w.length();
    }
}

/* 1차 풀이

1. 아이디어 : 문자열 dictoinary를 1.길이 2.사전순으로 커스텀 정렬
             for문으로 탐색했을때 첫 정답이 답

2. 시간복잡도 : O(NlogN*N) N = 문자열 s의 길이

3. 자료구조/알고리즘 : 커스텀 정렬, 포인터

 */

class Solution {
    // 답 여러개일때 답 기준
    // 1. 가장 긴 단어
    // 2. 길이가 같다면 사전순

    public String findLongestWord(String s, List<String> dictionary) {

        Collections.sort(dictionary, (a,b) ->{
            if(a.length() == b.length()) return a.compareTo(b);
            return b.length() - a.length();
        });

        for(String word : dictionary) {
            // 가지치기
            if(word.length() > s.length()) continue;
            if(checkWord(s, word)) return word;
        }

        return "";
    }

    // word가 만들 수 있는지 check
    private boolean checkWord(String s, String w) {

        // 원본에서 그 문자열을 만들 수 있는지 판단
        int wl = 0; 

        for(int i=0; i<s.length(); i++) {
            if(wl == w.length()) return true;
            if(s.charAt(i) == w.charAt(wl)) wl++;
        }

        return wl == w.length();
    }
}