class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []

        def backtrack(path, remain, total):
            if total == target:
                ans.append(path)
                return
            if total > target:
                return
            for i in range(len(remain)):
                new_path = path + [remain[i]]
                new_remain = remain[i:]
                new_total = total + remain[i]
                backtrack(new_path, new_remain, new_total)

        backtrack([], candidates, 0)

        return ans
