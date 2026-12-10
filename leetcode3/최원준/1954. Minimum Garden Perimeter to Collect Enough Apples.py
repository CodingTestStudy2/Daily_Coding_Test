#

'''
1. 아이디어 :
정사각형 크기를 키우면서, 추가되는 테두리의 사과를 누적

2. 시간복잡도 :
    O(???)

3. 자료구조/알고리즘 :
누적합

'''
class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        '''
        side
        2 = 1,1 + 1,0 + 1,1 = 1*3 + 1*2 = 5 = 1 * 5
        4 = 2,2 + 2,1 + 2,0 + 2,1 + 2,2 = 2*5 + 3*2 = 16 = 2 * 8
        6 = 3,3 + 3,2 + 3,1 + 3,0 + 3,1 + 3,2 + 3,3 = 3*7 + 6*2 = 33 = 3 * 11
        8 = 4,4 + 4,3 + 4,2 + 4,1 + 4,0 + 4,1 + 4,2 + 4,3 + 4,4 = 4*9 + 10*2 = 56 = 4 : 14
        '''

        # print(4*5/2)
        n = 0
        total = 0

        while total < neededApples:
            n += 2
            side = (n/2 * (n+1)) + ( (n/2) * ((n/2) + 1) / 2 ) * 2
            dups = n*4
            sides4 = side * 4 - dups
            
            total += sides4

        return n * 4
