#

'''
1. 아이디어 :
완전 탐색

2. 시간복잡도 :
    O(26*n*2 + 26*n*2 + n*2)

3. 자료구조/알고리즘 :
-

'''
class Solution:
    def minCharacters(self, a: str, b: str) -> int:
        
        def condition1():
            ans = float('inf')

            for order in range(ord('a'), ord('z')):
                count = 0

                for c in a:
                    if ord(c) > order:
                        count+=1
                for c in b:
                    if ord(c) <= order:
                        count+=1
                ans = min(ans, count)
            return ans

        def condition2():
            ans = float('inf')

            for order in range(ord('a'), ord('z')):
                count = 0

                for c in b:
                    if ord(c) > order:
                        count+=1
                for c in a:
                    if ord(c) <= order:
                        count+=1
                ans = min(ans, count)
            return ans

        def condition3():
            counter = [0] * 26
            
            for c in a + b:
                counter[ord(c) - ord('a')] += 1
            return len(a) + len(b) - max(counter)
            
        
        return min(condition1(), condition2(), condition3())
