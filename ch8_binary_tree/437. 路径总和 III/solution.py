# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        # 遍历所有节点法
        # def dfs(node, target):
        #     if node is None:
        #         return 0
        #     target -= node.val

        #     cnt = 0
        #     if target == 0:
        #         cnt += 1
        #     left = dfs(node.left, target)
        #     right = dfs(node.right, target)
        #     return cnt + left + right

        # def traversal(node):
        #     if node is None:
        #         return 0
        #     cnt = dfs(node, targetSum)
        #     left = traversal(node.left)
        #     right = traversal(node.right)
        #     return cnt + left + right

        # return traversal(root)

        # 前缀和法
        # 记录前缀和
        prefix = {0: 1}

        def dfs(node: TreeNode, curr_sum: int):
            if node is None:
                return 0
            # 更新前缀和
            curr_sum += node.val
            # 统计以当前节点为终点的合法路径数
            cnt = prefix.get(curr_sum - targetSum, 0)
            # 记录当前前缀和
            prefix[curr_sum] = prefix.get(curr_sum, 0) + 1
            # 递归左右子树
            left = dfs(node.left, curr_sum)
            right = dfs(node.right, curr_sum)
            # 回溯
            prefix[curr_sum] -= 1

            return cnt + left + right

        return dfs(root, 0)
