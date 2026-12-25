class Solution:
    def smallestValue(self, n: int) -> int:

        def calc(num):
            total = 0
            i = 2

            while i * i <= num:
                while num % i == 0:
                    total += i
                    num //= i

                i += 1

            if num > 1:
                total += num

            return total

        while True:
            value = calc(n)

            if value == n:
                return n

            n = value
