# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root) -> bool:
        def height(node):
            if not node:
                return 0

            left = height(node.left)
            right = height(node.right)

            if left == -1 or right == -1 or abs(left - right) > 1:
                return -1

            return 1 + max(left, right)

        return height(root) != -1

if __name__ == "__main__":
    solution = Solution()
    tests = [
        ("Empty tree", None, True),
        ("Single node", TreeNode(1), True),
        ("One child", TreeNode(1, left=TreeNode(2)), True),
        ("Two leaves", TreeNode(1, TreeNode(2), TreeNode(3)), True),
        (
            "Example 1: subtree heights differ by one",
            TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7))),
            True,
        ),
        (
            "Example 2: unbalanced tree",
            TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4), TreeNode(4)),
                                 TreeNode(3)), TreeNode(2)),
            False,
        ),
        (
            "Three-node left chain",
            TreeNode(1, left=TreeNode(2, left=TreeNode(3))),
            False,
        ),
        (
            "Three-node right chain",
            TreeNode(1, right=TreeNode(2, right=TreeNode(3))),
            False,
        ),
        (
            "Equal root subtree heights, but unbalanced below",
            TreeNode(1,
                     TreeNode(2, left=TreeNode(3, left=TreeNode(4))),
                     TreeNode(2, right=TreeNode(3, right=TreeNode(4)))),
            False,
        ),
    ]

    for name, root, expected in tests:
        actual = solution.isBalanced(root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")


# Given a binary tree, determine if it is height-balanced.
#
#
#
# Example 1:
#
#
# Input: root = [3,9,20,null,null,15,7]
# Output: true
# Example 2:
#
#
# Input: root = [1,2,2,3,3,null,null,4,4]
# Output: false
# Example 3:
#
# Input: root = []
# Output: true
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [0, 5000].
# -104 <= Node.val <= 104
