# Definition for a binary tree node.
from typing import List


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


# time: O(n), space: O(n)
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', nodes: 'List[TreeNode]') -> 'TreeNode':
        to_search: set[TreeNode] = set(nodes)
        
        search_stack: list[TreeNode] = []
        lca_index = -1
        result: TreeNode | None = None

        def dfs(node: TreeNode | None):
            nonlocal to_search, search_stack, lca_index, result
            if node is None:
                return
            
            if not to_search: # already found all nodes
                return

            search_stack.append(node)

            if node in to_search:
                to_search.remove(node)
                if lca_index == -1: # first found node
                    lca_index = len(search_stack) - 1 # mark index in search_stack

                if not to_search: # already found all nodes, record result and return
                    result = search_stack[lca_index]
                    return

            dfs(node.left)
            dfs(node.right)

            search_stack.pop()

            # if len(search_stack) is reduced to be smaller than lca_index, reduce lca_index too
            if lca_index != -1 and lca_index >= len(search_stack):
                lca_index = len(search_stack) - 1

            return

        dfs(root)

        assert result is not None, "result should not be None"
        return result
