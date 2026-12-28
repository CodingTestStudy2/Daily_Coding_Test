class Solution:

    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.invalid_set = set()

    def flip(self) -> list[int]:
        while True:
            x = random.randrange(self.m)
            y = random.randrange(self.n)

            if (x, y) not in self.invalid_set:
                self.invalid_set.add((x, y))
                return [x, y]

    def reset(self) -> None:
        self.invalid_set.clear()
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(m, n)
# param_1 = obj.flip()
# obj.reset()
