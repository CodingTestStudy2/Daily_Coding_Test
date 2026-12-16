class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:
        reserved = defaultdict(list)

        for row, seat in reservedSeats:
            if row-1 not in reserved:
                reserved[row-1] = [1, 1, 1] # left, mid, right
            if 2<=seat<=5:
                reserved[row-1][0] = 0
            if 4<=seat<=7:
                reserved[row-1][1] = 0
            if 6<=seat<=9:
                reserved[row-1][2] = 0
        
        ans = (n - len(reserved)) * 2

        for left, mid, right in reserved.values():
            if left and right:
                ans += 2
                continue
            ans += max(left, mid, right)
        return ans

            
        

