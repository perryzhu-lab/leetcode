class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def backtrack(i, j, k, visited):
            if i < 0 or i >= m or j < 0 or j >= n:
                return False
            if (i, j) in visited:
                return False
            if board[i][j] != word[k]:
                return False

            if k == len(word) - 1:
                return True

            new_visited = visited | {(i, j)}

            return (
                backtrack(i, j - 1, k + 1, new_visited)
                or backtrack(i, j + 1, k + 1, new_visited)
                or backtrack(i - 1, j, k + 1, new_visited)
                or backtrack(i + 1, j, k + 1, new_visited)
            )

        visited = set()
        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0, visited):
                    return True

        return False
