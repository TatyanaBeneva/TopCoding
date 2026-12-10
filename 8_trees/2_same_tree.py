# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isSameTree(p, q):
    """
    :type p: TreeNode
    :type q: TreeNode
    :rtype: bool
    """

    if not p and not q:
        return True

    if p and q and p.val == q.val:
        return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
    else:
        return False

if __name__ == "__main__":
    # Example 1: identical values and structure.
    p = TreeNode(1, TreeNode(2), TreeNode(3))
    q = TreeNode(1, TreeNode(2), TreeNode(3))
    print(isSameTree(p, q))  # True

    # Example 2: same values, but different structure.
    p = TreeNode(1, left=TreeNode(2))
    q = TreeNode(1, right=TreeNode(2))
    print(isSameTree(p, q))  # False

    # Example 3: same structure, but different child values.
    p = TreeNode(1, TreeNode(2), TreeNode(1))
    q = TreeNode(1, TreeNode(1), TreeNode(2))
    print(isSameTree(p, q))  # False

    # Empty trees and single-node trees.
    print(isSameTree(None, None))  # True
    print(isSameTree(TreeNode(1), None))  # False
    print(isSameTree(None, TreeNode(1)))  # False
    print(isSameTree(TreeNode(1), TreeNode(1)))  # True
    print(isSameTree(TreeNode(1), TreeNode(2)))  # False

    # A difference deeper in the trees.
    p = TreeNode(1, left=TreeNode(2, right=TreeNode(3)))
    q = TreeNode(1, left=TreeNode(2, right=TreeNode(4)))
    print(isSameTree(p, q))  # False


# Given the roots of two binary trees p and q, write a function to check if they are the same or not.
#
# Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.
#
#
#
# Example 1:
#
#
# Input: p = [1,2,3], q = [1,2,3]
# Output: true
# Example 2:
#
#
# Input: p = [1,2], q = [1,null,2]
# Output: false
# Example 3:
#
#
# Input: p = [1,2,1], q = [1,1,2]
# Output: false
#
#
# Constraints:
#
# The number of nodes in both trees is in the range [0, 100].
# -104 <= Node.val <= 104
