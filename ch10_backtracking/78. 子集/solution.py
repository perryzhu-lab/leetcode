class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []

        # def backtrack(path, remain, k):
        #     if len(path) == k:
        #         ans.append(path)
        #         return
        #     for i in range(len(remain)):
        #         new_path = path + [remain[i]]
        #         new_remain = remain[i + 1 :]
        #         backtrack(new_path, new_remain, k)

        # for i in range(len(nums) + 1):
        #     backtrack([], nums, i)

        def backtrack(path, remain):
            ans.append(path)

            for i in range(len(remain)):
                new_path = path + [remain[i]]
                new_remain = remain[i + 1 :]
                backtrack(new_path, new_remain)

        backtrack([], nums)

        return ans
