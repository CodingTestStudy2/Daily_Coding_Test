'''
1. 아이디어 :
단순 구현 문제.
&,; 분기에 따라 구현.

2. 시간복잡도 :
o(n)

3. 자료구조/알고리즘 :
'''

class Solution:
    def entityParser(self, text: str) -> str:
        dic = {
            'quot': '"',
            'apos': "'",
            'amp': '&',
            'gt': '>',
            'lt': '<',
            'frasl': '/'
        }

        new = ''
        tmp = ''
        in_progress = False
        
        for string in text:
            # print(tmp, new)
            if in_progress:
                if string == '&':
                    new += '&' + tmp
                    tmp = ''
                elif string == ';':
                    if tmp in dic:
                        new += dic[tmp]
                    else:
                        new += '&' + tmp + ';'
                    tmp = ''
                    in_progress = False
                else:
                    tmp += string
            else:
                if string == '&':
                    in_progress = True
                else:
                    new += string
        
        if in_progress:
            new += '&'

        return new