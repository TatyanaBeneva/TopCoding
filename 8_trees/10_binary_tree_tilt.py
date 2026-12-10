# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):
    def findTilt(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        # tilt_sum = 0
        #
        # def value_sum(node):
        #     nonlocal tilt_sum
        #     if not node:
        #         return 0
        #
        #     left = value_sum(node.left)
        #     right = value_sum(node.right)
        #     tilt_sum += abs(left - right)
        #
        #     return node.val + left + right
        #
        # value_sum(root)
        # return tilt_sum

        tilt_sum = 0
        subtree_sums = {None: 0}
        stack = [(root, False)]

        while stack:
            node, expanded = stack.pop()

            if not node:
                continue

            if expanded:
                left_sum = subtree_sums[node.left]
                right_sum = subtree_sums[node.right]
                tilt_sum += abs(left_sum - right_sum)
                subtree_sums[node] = node.val + left_sum + right_sum
            else:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))

        return tilt_sum


if __name__ == "__main__":
    solution = Solution()
    tests = [
        ("Empty tree", None, 0),
        ("Single node", TreeNode(10), 0),
        ("Example 1", TreeNode(1, TreeNode(2), TreeNode(3)), 1),
        (
            "Example 2",
            TreeNode(4, TreeNode(2, TreeNode(3), TreeNode(5)),
                     TreeNode(9, right=TreeNode(7))),
            15,
        ),
        (
            "Example 3",
            TreeNode(21, TreeNode(7, TreeNode(1, TreeNode(3), TreeNode(3)), TreeNode(1)),
                     TreeNode(14, TreeNode(2), TreeNode(2))),
            9,
        ),
        ("Equal subtree sums", TreeNode(10, TreeNode(4), TreeNode(4)), 0),
        ("Left child only", TreeNode(1, left=TreeNode(5)), 5),
        ("Right child only", TreeNode(1, right=TreeNode(5)), 5),
        (
            "Left chain",
            TreeNode(1, left=TreeNode(2, left=TreeNode(3))),
            8,
        ),
        ("Negative values", TreeNode(0, TreeNode(-2), TreeNode(3)), 5),
        (
            "Zero root tilt, nonzero tilt below",
            TreeNode(0, left=TreeNode(2, left=TreeNode(-2))),
            2,
        ),
    ]

    # A deep tree checks that the solution does not depend on recursion limits.
    deep_root = TreeNode(1)
    current = deep_root
    for _ in range(9999):
        current.right = TreeNode(1)
        current = current.right
    tests.append(("10,000-node chain of ones", deep_root, 49995000))

    for name, root, expected in tests:
        actual = solution.findTilt(root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")


# Given the root of a binary tree, return the sum of every tree node's tilt.
#
# The tilt of a tree node is the absolute difference between the sum of all left subtree node values and all right subtree node values. If a node does not have a left child, then the sum of the left subtree node values is treated as 0. The rule is similar if the node does not have a right child.
#
#
#
# Example 1:
#
#
# Input: root = [1,2,3]
# Output: 1
# Explanation:
# Tilt of node 2 : |0-0| = 0 (no children)
# Tilt of node 3 : |0-0| = 0 (no children)
# Tilt of node 1 : |2-3| = 1 (left subtree is just left child, so sum is 2; right subtree is just right child, so sum is 3)
# Sum of every tilt : 0 + 0 + 1 = 1
# Example 2:
#
#
# Input: root = [4,2,9,3,5,null,7]
# Output: 15
# Explanation:
# Tilt of node 3 : |0-0| = 0 (no children)
# Tilt of node 5 : |0-0| = 0 (no children)
# Tilt of node 7 : |0-0| = 0 (no children)
# Tilt of node 2 : |3-5| = 2 (left subtree is just left child, so sum is 3; right subtree is just right child, so sum is 5)
# Tilt of node 9 : |0-7| = 7 (no left child, so sum is 0; right subtree is just right child, so sum is 7)
# Tilt of node 4 : |(3+5+2)-(9+7)| = |10-16| = 6 (left subtree values are 3, 5, and 2, which sums to 10; right subtree values are 9 and 7, which sums to 16)
# Sum of every tilt : 0 + 0 + 0 + 2 + 7 + 6 = 15
# Example 3:
#
#
# Input: root = [21,7,14,1,1,2,2,3,3]
# Output: 9
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [0, 104].
# -1000 <= Node.val <= 1000
