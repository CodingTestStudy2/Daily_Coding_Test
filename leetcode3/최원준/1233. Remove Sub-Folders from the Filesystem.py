#

'''
1. 아이디어 :
정렬하면 sub-folder가 항상 뒤에 오게 됩니다.

2. 시간복잡도 :
    O(nlogn + n)

3. 자료구조/알고리즘 :
정렬.

'''
class Solution:
    def removeSubfolders(self, folder: list[str]) -> list[str]:
        folder.sort()
        ans = []

        for path in folder:
            if ans and path.startswith(ans[-1] + "/"):
                continue
            ans.append(path)
        return ans
