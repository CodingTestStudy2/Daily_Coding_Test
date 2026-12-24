#

'''
1. 아이디어 :
백트래킹으로 모든 조합을 구합니다

2. 시간복잡도 :
    O(3**n * n)

3. 자료구조/알고리즘 :
백트래킹

'''
class Solution:
    def maxProduct(self, s: str) -> int:
        
        
        def is_palindrome(char_array):
            n = len(char_array)
            if n % 2 == 0:
                left = n // 2 - 1
                right = n // 2
            else:
                left = n // 2
                right = n // 2

            while left >= 0 and right < n:
                if char_array[left] != char_array[right]:
                    return False
                left -= 1
                right += 1
            return True
        
        def backtrack(i):
            nonlocal ans

            if i == n:
                if is_palindrome(arr1) and is_palindrome(arr2):
                    ans = max(ans, len(arr1) * len(arr2))
                return
            
            arr1.append(s[i])
            backtrack(i+1)
            arr1.pop()

            arr2.append(s[i])
            backtrack(i+1)
            arr2.pop()

            backtrack(i+1)
        
        arr1 = []
        arr2 = []
        n = len(s)
        ans = 0
        
        backtrack(0)

        return ans

                
