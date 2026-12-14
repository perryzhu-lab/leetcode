class Solution:
    def partition(self, s: str) -> list[list[str]]:
        ans = []

        def huiwen(s):
            for i in range(len(s) // 2):
                if s[i] != s[len(s) - i - 1]:
                    return False

            return True

        def backtrack(path, remain):
            if remain == "":
                ans.append(path)
                return
            for i in range(len(remain)):
                substr = remain[: i + 1]
                if not huiwen(substr):
                    continue

                new_path = path + [substr]
                new_remain = remain[i + 1 :]
                backtrack(new_path, new_remain)

        backtrack([], s)

        return ans
