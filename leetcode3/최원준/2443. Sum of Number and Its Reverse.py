class Solution:
    def sumOfNumberAndReverse(self, num: int) -> bool:
        for x in range(num + 1):
            reversed_x = int(str(x)[::-1])

            if x + reversed_x == num:
                return True

        return False
