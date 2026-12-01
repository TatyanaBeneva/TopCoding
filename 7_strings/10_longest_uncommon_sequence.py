def findLUSlength(a, b):
    """
    :type a: str
    :type b: str
    :rtype: int
    """
    if a == b:
        return -1

    return max(len(a), len(b))








print(findLUSlength("aba", "cdc"))  # Expected: 3
print(findLUSlength("aaa", "bbb"))  # Expected: 3
print(findLUSlength("aaa", "aaa"))  # Expected: -1

# Inputs with 6–10 characters per string
print(findLUSlength("abcdef", "ghijkl"))  # Expected: 6
print(findLUSlength("abcdefgh", "abcdefgh"))  # Expected: -1
print(findLUSlength("abcdefghij", "abcdef"))  # Expected: 10
print(findLUSlength("abcdef", "abcdefgh"))  # Expected: 8
print(findLUSlength("abcdefghi", "abcdefghx"))  # Expected: 9


# Given two strings a and b, return the length of the longest uncommon subsequence between a and b. If no such uncommon subsequence exists, return -1.
#
# An uncommon subsequence between two strings is a string that is a subsequence of exactly one of them.
#
#
#
# Example 1:
#
# Input: a = "aba", b = "cdc"
# Output: 3
# Explanation: One longest uncommon subsequence is "aba" because "aba" is a subsequence of "aba" but not "cdc".
# Note that "cdc" is also a longest uncommon subsequence.
# Example 2:
#
# Input: a = "aaa", b = "bbb"
# Output: 3
# Explanation: The longest uncommon subsequences are "aaa" and "bbb".
# Example 3:
#
# Input: a = "aaa", b = "aaa"
# Output: -1
# Explanation: Every subsequence of string a is also a subsequence of string b. Similarly, every subsequence of string b is also a subsequence of string a. So the answer would be -1.
#
#
# Constraints:
#
# 1 <= a.length, b.length <= 100
# a and b consist of lower-case English letters.
