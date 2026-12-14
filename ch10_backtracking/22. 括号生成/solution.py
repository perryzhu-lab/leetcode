class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []

        def backtrack(path, left, right):
            if left == n and right == n:
                ans.append(path)
                return
            if left < n:
                new_path = path + "("
                new_left = left + 1
                backtrack(new_path, new_left, right)
            if left > right:
                new_path = path + ")"
                new_right = right + 1
                backtrack(new_path, left, new_right)

        backtrack("", 0, 0)
        return ans
