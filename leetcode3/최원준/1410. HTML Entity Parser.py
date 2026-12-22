#

'''
1. 아이디어 :
파이썬 replace 메서드 사용

2. 시간복잡도 :
    O(6 * n)

3. 자료구조/알고리즘 :
-

'''


class Solution:
    def entityParser(self, text: str) -> str:
        parse_map = {}
        parse_map["&quot;"] = '"'
        parse_map["&apos;"] = "'"
        
        parse_map["&gt;"] = ">"
        parse_map["&lt;"] = "<"
        parse_map["&frasl;"] = "/"

        parse_map["&amp;"] = "&" #마지막

        for key, val in parse_map.items():
            text = text.replace(key, val)

        return text
