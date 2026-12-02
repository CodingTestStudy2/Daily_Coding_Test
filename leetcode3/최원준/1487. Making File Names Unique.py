class Solution:
    def getFolderNames(self, names: list[str]) -> list[str]:
        next_name = {}
        ans = []

        for name in names:
            if name not in next_name:
                next_name[name] = 1
                ans.append(name)
                continue

            k = next_name[name]

            while f"{name}({k})" in next_name:
                k += 1

            folder_name = f"{name}({k})"

            next_name[name] = k + 1
            next_name[folder_name] = 1

            ans.append(folder_name)

        return ans
