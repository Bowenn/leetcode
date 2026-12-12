
from collections import defaultdict


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:

        trees_cache: dict[int, dict[int, list[TreeNode | None] | None]] = defaultdict(
            lambda: defaultdict(lambda: None)
        )

        def build_trees(l: int, r: int) -> list[TreeNode | None]:
            if l >= r:
                return [None]
            
            res: list[TreeNode | None] = []

            for i in range(l, r):
                left_trees = trees_cache[l][i]
                if left_trees is None:
                    left_trees = build_trees(l, i)
                    trees_cache[l][i] = left_trees

                right_trees = trees_cache[i + 1][r]
                if right_trees is None:
                    right_trees = build_trees(i + 1, r)
                    trees_cache[i + 1][r] = right_trees

                for left_node in left_trees:
                    for right_node in right_trees:
                        res.append(TreeNode(i, left_node, right_node))

            return res
        
        return build_trees(1, n + 1)
