# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):
    def preorderTraversal(self, root):
        """
        :type root: TreeNode
        :rtype: List[int]
        """
        if not root:
            return []

        result = []
        stack = [root]

        while stack:
            node = stack.pop()
            result.append(node.val)

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

        return result

if __name__ == "__main__":
    solution = Solution()
    tests = [
        (
            "Example 1",
            TreeNode(1, right=TreeNode(2, left=TreeNode(3))),
            [1, 2, 3],
        ),
        ("Empty tree", None, []),
        ("Single node", TreeNode(1), [1]),
        ("Two children", TreeNode(1, TreeNode(2), TreeNode(3)), [1, 2, 3]),
        (
            "Full tree",
            TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
                     TreeNode(3, TreeNode(6), TreeNode(7))),
            [1, 2, 4, 5, 3, 6, 7],
        ),
        (
            "Left chain",
            TreeNode(1, left=TreeNode(2, left=TreeNode(3))),
            [1, 2, 3],
        ),
        (
            "Right chain",
            TreeNode(1, right=TreeNode(2, right=TreeNode(3))),
            [1, 2, 3],
        ),
        (
            "Missing children on opposite sides",
            TreeNode(1, TreeNode(2, right=TreeNode(4)),
                     TreeNode(3, left=TreeNode(5))),
            [1, 2, 4, 3, 5],
        ),
        (
            "Zero, negative, and duplicate values",
            TreeNode(0, TreeNode(-2, right=TreeNode(-2)), TreeNode(3)),
            [0, -2, -2, 3],
        ),
    ]

    for name, root, expected in tests:
        actual = solution.preorderTraversal(root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")


# Given the root of a binary tree, return the preorder traversal of its nodes' values.
#
#
#
# Example 1:
#
#
# Input: root = [1,null,2,3]
# Output: [1,2,3]
# Example 2:
#
# Input: root = []
# Output: []
# Example 3:
#
# Input: root = [1]
# Output: [1]
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [0, 100].
# -100 <= Node.val <= 100
#
#
# Follow up: Recursive solution is trivial, could you do it iteratively?
