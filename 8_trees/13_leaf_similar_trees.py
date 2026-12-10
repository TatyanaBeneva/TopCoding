# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def leafSimilar(self, root1, root2):
        """
        :type root1: TreeNode
        :type root2: TreeNode
        :rtype: bool
        """
        stack1 = [root1]
        stack2 = [root2]
        seq1 = []
        seq2 = []

        while stack1 and stack2:
            node1 = stack1.pop()
            node2 = stack2.pop()

            if not node1 and not node2:
                continue

            if node1:
                if not node1.left and not node1.right:
                    seq1.append(node1.val)

                if node1.right:
                    stack1.append(node1.right)

                if node1.left:
                    stack1.append(node1.left)

            if node2:
                if not node2.left and not node2.right:
                    seq2.append(node2.val)
                if node2.right:
                    stack2.append(node2.right)

                if node2.left:
                    stack2.append(node2.left)

        for i in range(min(len(seq1), len(seq2))):
            if seq1[i] != seq2[i]:
                return False

        return True

# Consider all the leaves of a binary tree, from left to right order, the values of those leaves form a leaf value sequence.
#
#
#
# For example, in the given tree above, the leaf value sequence is (6, 7, 4, 9, 8).
#
# Two binary trees are considered leaf-similar if their leaf value sequence is the same.
#
# Return true if and only if the two given trees with head nodes root1 and root2 are leaf-similar.
#
#
#
# Example 1:
#
#
# Input: root1 = [3,5,1,6,2,9,8,null,null,7,4], root2 = [3,5,1,6,7,4,2,null,null,null,null,null,null,9,8]
# Output: true
# Example 2:
#
#
# Input: root1 = [1,2,3], root2 = [1,3,2]
# Output: false
#
#
# Constraints:
#
# The number of nodes in each tree will be in the range [1, 200].
# Both of the given trees will have values in the range [0, 200].