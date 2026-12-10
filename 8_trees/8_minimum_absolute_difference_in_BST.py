# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):
    def getMinimumDifference(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        min_value = float('inf')
        previous = None
        stack = []
        current = root

        # Inorder traversal visits BST values in sorted order.
        while current is not None or stack:
            if current is not None:
                stack.append(current)
                current = current.left
            else:
                current = stack.pop()
                if previous is not None:
                    min_value = min(min_value, current.val - previous)
                previous = current.val
                current = current.right

        return min_value

if __name__ == "__main__":
    solution = Solution()
    tests = [
        (
            "Example 1",
            TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6)),
            1,
        ),
        (
            "Example 2",
            TreeNode(1, TreeNode(0), TreeNode(48, TreeNode(12), TreeNode(49))),
            1,
        ),
        ("Two nodes, left child", TreeNode(10, left=TreeNode(4)), 6),
        ("Two nodes, right child", TreeNode(2, right=TreeNode(9)), 7),
        (
            "Closest pair is not parent and child",
            TreeNode(10, TreeNode(5, right=TreeNode(9)), TreeNode(20)),
            1,
        ),
        (
            "Minimum deeper in left subtree",
            TreeNode(50, TreeNode(20, TreeNode(10), TreeNode(23)), TreeNode(90)),
            3,
        ),
        (
            "Minimum deeper in right subtree",
            TreeNode(20, TreeNode(0), TreeNode(50, TreeNode(46), TreeNode(90))),
            4,
        ),
        (
            "Left chain",
            TreeNode(30, left=TreeNode(18, left=TreeNode(10, left=TreeNode(7)))),
            3,
        ),
        (
            "Right chain",
            TreeNode(0, right=TreeNode(8, right=TreeNode(13, right=TreeNode(30)))),
            5,
        ),
        ("Boundary values", TreeNode(0, right=TreeNode(100000)), 100000),
    ]

    for name, root, expected in tests:
        actual = solution.getMinimumDifference(root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")


# Given the root of a Binary Search Tree (BST), return the minimum absolute difference between the values of any two different nodes in the tree.
#
#
#
# Example 1:
#
#
# Input: root = [4,2,6,1,3]
# Output: 1
# Example 2:
#
#
# Input: root = [1,0,48,null,null,12,49]
# Output: 1
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [2, 104].
# 0 <= Node.val <= 105
#
