class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        '''
        0
        01
        0110
        01101001
        
        0110
        1001
        1001
        0110
        
        0110
        1001
        1001
        0110
        1001
        0110
        0110
        1001
        '''

        if n == 1:
            return 0
        
        mid = 2 ** (n-2)
        if k <=mid:
            return self.kthGrammar(n-1, k)
        else:
            return 1 - self.kthGrammar(n-1, k-mid)
