class Solution {
    public long wonderfulSubstrings(String word) {
        long[] cnt = new long[1024];
        
        cnt[0] = 1;
        
        long result = 0;
        int mask = 0;
        
        for (int i = 0; i < word.length(); i++) {
            int charIndex = word.charAt(i) - 'a';
            mask ^= (1 << charIndex);
            
            result += count[mask];
            
            for (int bit = 0; bit < 10; bit++) {
                int targetMask = mask ^ (1 << bit);
                result += cnt[targetMask];
            }
            
            cnt[mask]++;
        }
        
        return result;
    }
}
