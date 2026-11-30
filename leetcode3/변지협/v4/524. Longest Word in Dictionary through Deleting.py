'''
1. 아이디어 :
dictionary의 각 단어 d가 s의 부분 수열인지 확인한다.
s와 d를 뒤집어 스택으로 쓰고, s에서 한 글자씩 꺼내며 d의 마지막 글자와 같으면 d에서도 꺼낸다.
d가 모두 소진되면 부분 수열이므로 후보에 담는다.
후보 중 길이가 가장 긴 것만 남기고, 길이가 같으면 사전순으로 가장 앞선 것을 반환한다.

2. 시간복잡도 :
o(n * k) — n = len(s), k = len(dictionary)의 총 문자 수

3. 자료구조/알고리즘 :
list(스택), 문자열, 정렬

'''

class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        lst = []
        for d in dictionary:
            dlst = list(d[::-1])
            slst = list(s[::-1])

            while slst and dlst:
                curr = slst.pop()
                if dlst[-1] == curr:
                    dlst.pop()

            if not dlst:
                lst.append(d)

        if not lst:
            return ''

        _max = max([len(i) for i in lst])
        lst = [i for i in lst if len(i) == _max]

        return sorted(lst)[0]
