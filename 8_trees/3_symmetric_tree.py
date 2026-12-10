# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution(object):
    def isSymmetric(self, root):
        """
        :type root: TreeNode
        :rtype: bool
        """

        def tns(node_left, node_right):
            if not node_left and not node_right:
                return True

            if not node_left or not node_right:
                return False

            return (
                node_left.val == node_right.val
                and tns(node_left.left, node_right.right)
                and tns(node_left.right, node_right.left)
            )

        if not root:
            return True

        return tns(root.left, root.right)

if __name__ == "__main__":
    solution = Solution()
    tests = [
        ("Empty tree", None, True),
        ("Single node", TreeNode(1), True),
        ("Equal children", TreeNode(1, TreeNode(2), TreeNode(2)), True),
        ("Different children", TreeNode(1, TreeNode(2), TreeNode(3)), False),
        ("Only left child", TreeNode(1, left=TreeNode(2)), False),
        ("Only right child", TreeNode(1, right=TreeNode(2)), False),
        (
            "Example 1: symmetric tree",
            TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)),
                     TreeNode(2, TreeNode(4), TreeNode(3))),
            True,
        ),
        (
            "Example 2: children on the same side",
            TreeNode(1, TreeNode(2, right=TreeNode(3)),
                     TreeNode(2, right=TreeNode(3))),
            False,
        ),
        (
            "Symmetric tree with missing children",
            TreeNode(1, TreeNode(2, left=TreeNode(3)),
                     TreeNode(2, right=TreeNode(3))),
            True,
        ),
        (
            "Different values deeper in the tree",
            TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)),
                     TreeNode(2, TreeNode(5), TreeNode(3))),
            False,
        ),
    ]

    for name, root, expected in tests:
        try:
            actual = solution.isSymmetric(root)
            status = "PASS" if actual == expected else "FAIL"
            print(f"{name}: {actual} (expected {expected}) - {status}")
        except Exception as error:
            # Keep running so one error does not hide the remaining results.
            print(f"{name}: {type(error).__name__}: {error} (expected {expected}) - FAIL")


# Given the root of a binary tree, check whether it is a mirror of itself (i.e., symmetric around its center).
#
#
#
# Example 1:
#
#
# Input: root = [1,2,2,3,4,4,3]
# Output: true
# Example 2:
#
#
# Input: root = [1,2,2,null,3,null,3]
# Output: false
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [1, 1000].
# -100 <= Node.val <= 100
