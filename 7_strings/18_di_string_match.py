def diStringMatch(s):
    """
    :type s: str
    :rtype: List[int]
    """
    perm = []
    stack = []

    for i in range(len(s) + 1):
        stack.append(i)

        if i == len(s) or s[i] == "I":
            while stack:
                perm.append(stack.pop())

    return perm


print(diStringMatch("IDID"))
print(diStringMatch("III"))
print(diStringMatch("DDI"))


# A permutation perm of n + 1 integers of all the integers in the range [0, n] can be represented as a string s of length n where:
#
# s[i] == 'I' if perm[i] < perm[i + 1], and
# s[i] == 'D' if perm[i] > perm[i + 1].
# Given a string s, reconstruct the permutation perm and return it. If there are multiple valid permutations perm, return the lexicographically smallest permutation.
#
#
#
# Example 1:
#
# Input: s = "IDID"
# Output: [0, 2, 1, 4, 3]
# Example 2:
#
# Input: s = "III"
# Output: [0,1,2,3]
# Example 3:
#
# Input: s = "DDI"
# Output: [2,1,0,3]
#
#
# Constraints:
#
# 1 <= s.length <= 105
# s[i] is either 'I' or 'D'.