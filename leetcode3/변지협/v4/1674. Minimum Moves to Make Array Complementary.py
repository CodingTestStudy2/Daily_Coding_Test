'''
실패
'''
from collections import defaultdict
class Solution:
    def minMoves(self, nums: list[int], limit: int) -> int:
        dic = defaultdict(int)
        
        n = len(nums)
        lst = []
        
        for i in range(n//2):
            dic[nums[i]+nums[n-1-i]] += 1
            lst.append([nums[i],nums[n-1-i]])
        
        print(lst)

        sort_key = sorted(dic.items(),key= lambda x: x[1], reverse= True)

        ans = 0

        

        for a,b in lst:
            