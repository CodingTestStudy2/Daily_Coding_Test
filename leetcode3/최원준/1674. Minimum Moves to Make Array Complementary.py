class Solution:
    def minMoves(self, nums: list[int], limit: int) -> int:
        n = len(nums)

        counter = defaultdict(int) # 역으로 아낄 수 있는 횟수 구하기

        # for i in range(n//2):
        #     a = nums[i]
        #     b = nums[n-1-i]

        #     left = min(a,b) + 1
        #     right = max(a,b) + limit

        #     for target in range(left, right + 1):
        #         counter[target] += 1
            
        #     counter[a + b] += 1
        
        # return n - max(counter.values())


        for i in range(n//2):
            a = nums[i]
            b = nums[n-1-i]

            left = min(a,b) + 1
            right = max(a,b) + limit

            counter[left] += 1
            counter[right+1] -= 1
            counter[a+b] += 1
            counter[a+b+1] -= 1

        curr = 0
        max_save = 0 #prefix_sum
        for target in range(2, 2*limit+1):
            curr += counter[target]
            max_save = max(max_save, curr)
        return n - max_save
