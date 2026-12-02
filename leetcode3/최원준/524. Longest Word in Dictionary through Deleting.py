class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:

        def is_valid(dic_word):
            idx = 0

            for c in s:
                if c == dic_word[idx]:
                    idx += 1
                if idx == len(dic_word):
                    return True
            return False
        
        ans = ""
        for word in dictionary:
            valid = is_valid(word)
            if not valid:
                continue
            if len(ans) < len(word):
                ans = word
            elif len(ans) == len(word) and word < ans:
                ans = word
        return ans
