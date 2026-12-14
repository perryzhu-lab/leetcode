class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        ans = []

        # 判断(row, col)能不能放置皇后
        def is_valid(path, row, col):
            if col in path:
                return False
            # 遍历前i个皇后
            for i in range(len(path)):
                # 判断斜线冲突
                # 行下标之差的绝对值等于列下标之差的绝对值。
                if abs(row - i) == abs(col - path[i]):
                    return False
            return True

        def backtrack(path, row):
            # path：记录之前每一行皇后所在的列下标
            # row：当前准备放置皇后的行下标
            if row == n:
                ans.append(path)
                return

            for col in range(n):
                if not is_valid(path, row, col):
                    continue
                new_path = path + [col]
                new_row = row + 1
                backtrack(new_path, new_row)

        backtrack([], 0)

        res = []

        for path in ans:
            qipan = []
            for j in path:
                string = "." * j + "Q" + "." * (n - j - 1)
                qipan.append(string)

            res.append(qipan)

        return res
