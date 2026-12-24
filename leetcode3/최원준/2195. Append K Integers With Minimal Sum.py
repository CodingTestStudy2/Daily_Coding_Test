#

'''
1. 아이디어 :
단순히 존재하는지 확인하는 과정으로는 시간초과 발생.
nums를 정렬 후 i-1, i번째 인덱스에 있는 숫자 두개 사이에 들어갈 숫자들을 구합니다.

2. 시간복잡도 :
    O(nlogn + n)

3. 자료구조/알고리즘 :
-

'''

class Solution:
    def minimalKSum(self, nums: list[int], k: int) -> int:
        '''
        k = 6
        [5, 6] = 11
        [3, 8] = 11
        [1, 10] = 11
        1, 2, 3, 4, 7, 8 = 25
        1, 2, 4, 5, 6, 7 = 25
        2, 3, 4, 5, 6, 7 = 27

        3, 4, 5, 6 = (6 * 7) / 2 - (2 * 3) / 2 = 21 - 3
        '''

        def get_sum(prev, curr):
            return (curr * (curr+1) // 2) - ( (prev-1) * prev // 2 )

        n = len(nums)
        nums.sort()

        prev = 0
        ans = 0
        for curr in nums:
            if curr == prev: #중복
                continue
            nums_between = curr - prev - 1
            if k >= nums_between:
                k -= nums_between
                ans += get_sum(prev+1, curr-1)
                prev = curr
            else:
                curr = prev + k
                ans += get_sum(prev + 1, curr)
                return ans
        
        ans += get_sum(prev + 1, prev + k)
        return ans

