# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def isSubtree(self, root, subRoot):
        """
        :type root: TreeNode
        :type subRoot: TreeNode
        :rtype: bool
        """
        def is_identical(node1, node2):
            if not node1 and not node2:
                return True

            if not node1 or not node2:
                return False

            if node1.val != node2.val:
                return False

            return (
                is_identical(node1.left, node2.left)
                and is_identical(node1.right, node2.right)
            )

        if subRoot is None:
            return True

        if root is None:
            return False

        return (
            is_identical(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )


if __name__ == "__main__":
    solution = Solution()
    tests = [
        (
            "Example 1: matching left subtree",
            TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5)),
            TreeNode(4, TreeNode(1), TreeNode(2)),
            True,
        ),
        (
            "Example 2: extra descendant",
            TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2, left=TreeNode(0))), TreeNode(5)),
            TreeNode(4, TreeNode(1), TreeNode(2)),
            False,
        ),
        (
            "Entire tree matches",
            TreeNode(1, TreeNode(2), TreeNode(3)),
            TreeNode(1, TreeNode(2), TreeNode(3)),
            True,
        ),
        (
            "Matching right subtree",
            TreeNode(1, TreeNode(2), TreeNode(3, right=TreeNode(4))),
            TreeNode(3, right=TreeNode(4)),
            True,
        ),
        ("Matching leaf", TreeNode(1, TreeNode(2), TreeNode(3)), TreeNode(3), True),
        ("Value absent", TreeNode(1, TreeNode(2), TreeNode(3)), TreeNode(4), False),
        (
            "Same values, different structure",
            TreeNode(1, left=TreeNode(2)),
            TreeNode(1, right=TreeNode(2)),
            False,
        ),
        (
            "Candidate larger than tree",
            TreeNode(1),
            TreeNode(1, left=TreeNode(2)),
            False,
        ),
        (
            "Repeated value: match starts farther down",
            TreeNode(1, left=TreeNode(1, left=TreeNode(2))),
            TreeNode(1, left=TreeNode(2)),
            True,
        ),
        (
            "Negative and zero values",
            TreeNode(0, left=TreeNode(-2, right=TreeNode(-1))),
            TreeNode(-2, right=TreeNode(-1)),
            True,
        ),
        # Extra checks for the empty-tree behavior supported by this method.
        ("Both empty", None, None, True),
        ("Empty candidate", TreeNode(1), None, True),
        ("Empty main tree", None, TreeNode(1), False),
    ]

    for name, root, sub_root, expected in tests:
        actual = solution.isSubtree(root, sub_root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")


# Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.
#
# A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.
#
#
#
# Example 1:
#
#
# Input: root = [3,4,5,1,2], subRoot = [4,1,2]
# Output: true
# Example 2:
#
#
# Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
# Output: false
#
#
# Constraints:
#
# The number of nodes in the root tree is in the range [1, 2000].
# The number of nodes in the subRoot tree is in the range [1, 1000].
# -104 <= root.val <= 104
# -104 <= subRoot.val <= 104
