#

'''
1. 아이디어 :
사각형이 아닌, 사각형들을 하나의 탑으로 쌓았다고 가정하면서 풀 수 있습니다.
레이저가 벽에 도달할때마다 height는 올라가고, side는 왼쪽, 오른쪽에 위치합니다.
height를 p로 나눴을때 몫이 0 이면 꼭지점 도착.

2. 시간복잡도 :
    O(p/q)

3. 자료구조/알고리즘 :
-

'''

class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        height = 0
        side = 0

        while True:
            height += q
            side = 1 - side

            if height % p == 0:
                if side == 0:
                    return 2
                if (height//p) % 2 == 0:
                    return 0
                
                return 1
