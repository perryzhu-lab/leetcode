class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []

        def backtrack(path, remain):
            if remain == []:
                ans.append(path)
                return
            for i in range(len(remain)):
                new_path = path + [remain[i]]
                new_remain = remain[:i] + remain[i + 1 :]
                backtrack(new_path, new_remain)

        backtrack([], nums)
        return ans
