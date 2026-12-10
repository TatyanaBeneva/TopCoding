# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def postorderTraversal(self, root):
        """
        :type root: TreeNode
        :rtype: List[int]
        """
        if not root:
            return []

        result = []
        stack = [[root, False]]

        while stack:
            node, isExpanded = stack.pop()

            if isExpanded:
                result.append(node.val)
            else:
                stack.append([node, True])

                if node.right:
                    stack.append([node.right, False])

                if node.left:
                    stack.append([node.left, False])

        return result

if __name__ == "__main__":
    solution = Solution()
    tests = [
        (
            "Example 1",
            TreeNode(1, right=TreeNode(2, left=TreeNode(3))),
            [3, 2, 1],
        ),
        ("Empty tree", None, []),
        ("Single node", TreeNode(1), [1]),
        ("Two children", TreeNode(1, TreeNode(2), TreeNode(3)), [2, 3, 1]),
        (
            "Full tree",
            TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
                     TreeNode(3, TreeNode(6), TreeNode(7))),
            [4, 5, 2, 6, 7, 3, 1],
        ),
        (
            "Left chain",
            TreeNode(1, left=TreeNode(2, left=TreeNode(3))),
            [3, 2, 1],
        ),
        (
            "Right chain",
            TreeNode(1, right=TreeNode(2, right=TreeNode(3))),
            [3, 2, 1],
        ),
        (
            "Missing children on opposite sides",
            TreeNode(1, TreeNode(2, right=TreeNode(4)),
                     TreeNode(3, left=TreeNode(5))),
            [4, 2, 5, 3, 1],
        ),
        (
            "Zero, negative, and duplicate values",
            TreeNode(0, TreeNode(-2, right=TreeNode(-2)), TreeNode(3)),
            [-2, -2, 3, 0],
        ),
    ]

    for name, root, expected in tests:
        actual = solution.postorderTraversal(root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")


# Given the root of a binary tree, return the postorder traversal of its nodes' values.
#
#
#
# Example 1:
#
#
# Input: root = [1,null,2,3]
# Output: [3,2,1]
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
# The number of the nodes in the tree is in the range [0, 100].
# -100 <= Node.val <= 100
#
#
# Follow up: Recursive solution is trivial, could you do it iteratively?
