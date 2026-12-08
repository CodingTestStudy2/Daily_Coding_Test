#

'''
1. 아이디어 :
nums1, 2의 diff를 계산한 diffs
nums1을 정렬하고, 2와 가장 가까운 수를 nums1에서 찾는다(이분탐색)

2. 시간복잡도 :
    O(n + nlogn + n * logn)

3. 자료구조/알고리즘 :
이분탐색

'''
class Solution:
    def minAbsoluteSumDiff(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        MOD = 10**9 + 7
        total = 0

        def bs(nums, target):
            left, right = 0, len(nums)

            while left < right:
                mid = (left + right) // 2

                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left

        diffs = []

        for i in range(n):
            diff = abs(nums1[i] - nums2[i])
            diffs.append(diff)
            total += diff
        
        # print(diffs)
        nums1.sort()
        max_reduced = 0

        for i in range(n):
            diff = diffs[i]

            idx = bs(nums1, nums2[i])
            min_diff = diff

            if idx < n:
                min_diff = min(min_diff, abs(nums1[idx] - nums2[i]))
            if idx > 0:
                min_diff = min(min_diff, abs(nums1[idx-1] - nums2[i]))
            
            max_reduced = max(max_reduced, diff - min_diff)
        
        return (total - max_reduced) % MOD



