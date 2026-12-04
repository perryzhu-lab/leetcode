from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        minute = 0
        q = deque()
        fresh = 0

        # 初始化
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    fresh += 1

        # bfs
        while q and fresh > 0:
            size = len(q)

            for _ in range(size):
                i, j = q.popleft()

                # 感染上下左右的新鲜橘子
                directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for di, dj in directions:
                    ni = i + di
                    nj = j + dj
                    if ni < 0 or ni >= m or nj < 0 or nj >= n:
                        continue
                    if grid[ni][nj] == 1:
                        grid[ni][nj] += 1
                        q.append((ni, nj))
                        fresh -= 1
            minute += 1
        if fresh > 0:
            return -1
        else:
            return minute
