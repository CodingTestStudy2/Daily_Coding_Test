#.

'''
1. 아이디어 :
i번쨰 숫자를 방문할때마다 nums 딕셔너리에 카운트를 한다.
i번째 숫자는, 2의 제곱수들의 나머지가 nums 딕셔너리에 존재하는 만큼 ans에 더한다.

2. 시간복잡도 :
    O(n * 22)

3. 자료구조/알고리즘 :
hashmap

'''
class Solution:
    def countPairs(self, deliciousness: list[int]) -> int:
        MOD = 1_000_000_007
        good_meals = set()
        nums = defaultdict(int)

        delicious_value = 1
        while delicious_value <= 2**21:
            good_meals.add(delicious_value)
            delicious_value *= 2

        ans = 0

        for delicious in deliciousness:
            for target in good_meals:
                remain = target - delicious
                ans += nums.get(remain, 0)
            nums[delicious] += 1
        return ans % MOD
